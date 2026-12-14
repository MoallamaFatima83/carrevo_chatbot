"""
Carrevo Upgrade Verification Suite:
- Groq AI Chat & Context History Integration (plus fallback on timeout/429)
- Groq Whisper Speech-to-Text (/api/speech/transcribe) validation, fallback & normalization
- Groq Built-in `browser_search` (`openai/gpt-oss-20b` / `openai/gpt-oss-120b`), unsupported-model guard, & unverified fallback notice
- JWT Refresh Token flow & Revocation on Logout
- Chatbot 10-Question Functional Flow
"""

import io
import os
import sys
import unittest
import uuid
from unittest.mock import MagicMock, patch

import requests

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
BACKEND_DIR = os.path.abspath(os.path.join(BASE_DIR, "..", "backend"))
sys.path.insert(0, BACKEND_DIR)

from app import app
from db import get_connection
import ai_engine
import web_search


class CarrevoGroqVoiceStabilityTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        app.config["TESTING"] = True
        cls.app = app

    def setUp(self):
        self.client = self.app.test_client()
        self.created_emails = []

    def tearDown(self):
        if not self.created_emails:
            return
        conn = get_connection()
        try:
            with conn.cursor() as cur:
                cur.execute("DELETE FROM users WHERE email = ANY(%s);", (self.created_emails,))
            conn.commit()
        finally:
            conn.close()

    def register_user(self):
        suffix = uuid.uuid4().hex[:10]
        username = f"gv_{suffix}"
        email = f"gv_{suffix}@example.test"
        password = "StrongPassword#2026"
        self.created_emails.append(email)
        res = self.client.post(
            "/api/auth/register",
            json={"username": username, "email": email, "password": password},
        )
        self.assertEqual(res.status_code, 201, res.get_json())
        return res.get_json(), password

    # -----------------------------------------------------------------------
    # 1. Auth Refresh & Security Tests
    # -----------------------------------------------------------------------
    def test_01_refresh_token_security_and_logout_revocation(self):
        reg, password = self.register_user()
        access_token = reg["token"]
        refresh_token = reg.get("refresh_token")
        self.assertTrue(access_token)
        self.assertTrue(refresh_token)

        # Refresh token MUST NOT be accepted as an access token
        reject_refresh_as_access = self.client.get(
            "/api/auth/me",
            headers={"Authorization": f"Bearer {refresh_token}"},
        )
        self.assertEqual(reject_refresh_as_access.status_code, 401)

        # Access token works on /api/auth/me
        me_res = self.client.get(
            "/api/auth/me",
            headers={"Authorization": f"Bearer {access_token}"},
        )
        self.assertEqual(me_res.status_code, 200)
        self.assertEqual(me_res.get_json()["user"]["username"], reg["user"]["username"])

        # Refresh endpoint exchanges valid refresh_token for a new access + refresh pair
        ref_res = self.client.post("/api/auth/refresh", json={"refresh_token": refresh_token})
        self.assertEqual(ref_res.status_code, 200)
        ref_data = ref_res.get_json()
        self.assertTrue(ref_data.get("token"))
        self.assertTrue(ref_data.get("refresh_token"))

        # Logout revokes ALL issued access & refresh tokens via PostgreSQL token_version
        logout_res = self.client.post(
            "/api/auth/logout",
            headers={"Authorization": f"Bearer {ref_data['token']}"},
        )
        self.assertEqual(logout_res.status_code, 200)

        # Both old and refreshed tokens fail after logout
        self.assertEqual(
            self.client.get("/api/auth/me", headers={"Authorization": f"Bearer {ref_data['token']}"}).status_code,
            401,
        )
        self.assertEqual(
            self.client.post("/api/auth/refresh", json={"refresh_token": ref_data["refresh_token"]}).status_code,
            401,
        )

        # Can re-login cleanly
        login_res = self.client.post(
            "/api/auth/login",
            json={"email": reg["user"]["email"], "password": password},
        )
        self.assertEqual(login_res.status_code, 200)
        self.assertTrue(login_res.get_json().get("refresh_token"))

    # -----------------------------------------------------------------------
    # 2. Groq AI Chat + Context Retention + Local Fallback Tests
    # -----------------------------------------------------------------------
    def test_02_groq_ai_mode_context_and_secret_safety(self):
        reg, _ = self.register_user()
        token = reg["token"]
        session_id = f"groq_sess_{uuid.uuid4().hex[:8]}"

        fake_groq_resp = MagicMock()
        fake_groq_resp.status_code = 200
        fake_groq_resp.json.return_value = {
            "choices": [
                {"message": {"content": "Flask is a lightweight Python web framework for building REST APIs and backend services."}}
            ]
        }

        with patch.object(ai_engine, "AI_ENABLED", True), \
             patch.object(ai_engine, "AI_PROVIDER", "groq"), \
             patch.object(ai_engine, "GROQ_API_KEY", "gsk_test_secret_12345"), \
             patch("ai_engine.requests.post", return_value=fake_groq_resp) as mock_post:

            # Ensure secret key is NEVER exposed in /api/health or /api/ai/status
            health_res = self.client.get("/api/health").get_json()
            status_res = self.client.get("/api/ai/status").get_json()
            self.assertNotIn("gsk_test_secret_12345", str(health_res))
            self.assertNotIn("gsk_test_secret_12345", str(status_res))
            self.assertTrue(health_res["ai_status"]["is_configured"])
            self.assertTrue(health_res["ai_status"]["speech_stt_configured"])
            self.assertEqual(health_res["ai_status"]["provider"], "groq")

            # Turn 1
            res1 = self.client.post(
                "/api/chat",
                headers={"Authorization": f"Bearer {token}"},
                json={"message": "Explain Flask backend development.", "session_id": session_id},
            )
            self.assertEqual(res1.status_code, 200)
            d1 = res1.get_json()
            self.assertEqual(d1["mode"], "ai")
            self.assertIn("Flask", d1["reply"])

            # Turn 2 follow-up: confirm Turn 1 history from PostgreSQL is sent to Groq
            res2 = self.client.post(
                "/api/chat",
                headers={"Authorization": f"Bearer {token}"},
                json={"message": "Explain the previous answer in simpler language.", "session_id": session_id},
            )
            self.assertEqual(res2.status_code, 200)
            sent_payload = mock_post.call_args.kwargs["json"]
            sent_contents = [m["content"] for m in sent_payload["messages"]]
            self.assertTrue(any("Explain Flask backend development." in c for c in sent_contents))
            self.assertEqual(sent_payload["model"], ai_engine.GROQ_CHAT_MODEL)

    def test_03_groq_timeout_and_quota_fall_back_to_local(self):
        reg, _ = self.register_user()
        token = reg["token"]

        # Simulate timeout -> falls back to local knowledge engine without error
        with patch.object(ai_engine, "AI_ENABLED", True), \
             patch.object(ai_engine, "AI_PROVIDER", "groq"), \
             patch.object(ai_engine, "GROQ_API_KEY", "gsk_test_secret_12345"), \
             patch("ai_engine.requests.post", side_effect=requests.exceptions.Timeout("timed out")):

            res = self.client.post(
                "/api/chat",
                headers={"Authorization": f"Bearer {token}"},
                json={"message": "What is Python?"},
            )
            self.assertEqual(res.status_code, 200)
            data = res.get_json()
            self.assertEqual(data["mode"], "local")
            self.assertTrue(data["fallback_used"])
            self.assertIn("Python", data["reply"])

        # Simulate HTTP 429 rate limit -> falls back cleanly
        rate_resp = MagicMock()
        rate_resp.status_code = 429
        rate_resp.json.return_value = {"error": {"message": "Rate limit exceeded"}}
        with patch.object(ai_engine, "AI_ENABLED", True), \
             patch.object(ai_engine, "AI_PROVIDER", "groq"), \
             patch.object(ai_engine, "GROQ_API_KEY", "gsk_test_secret_12345"), \
             patch("ai_engine.requests.post", return_value=rate_resp):

            res2 = self.client.post(
                "/api/chat",
                headers={"Authorization": f"Bearer {token}"},
                json={"message": "What is PostgreSQL?"},
            )
            self.assertEqual(res2.status_code, 200)
            self.assertEqual(res2.get_json()["mode"], "local")
            self.assertTrue(res2.get_json()["fallback_used"])

    # -----------------------------------------------------------------------
    # 3. Groq Whisper Transcription Endpoint & Vocabulary Normalization Tests
    # -----------------------------------------------------------------------
    def test_04_speech_transcribe_validation_and_groq_whisper(self):
        reg, _ = self.register_user()
        token = reg["token"]

        # Requires auth
        unauth = self.client.post("/api/speech/transcribe")
        self.assertEqual(unauth.status_code, 401)

        # When unconfigured -> returns clean 503
        with patch.object(ai_engine, "GROQ_API_KEY", ""):
            res_unconf = self.client.post(
                "/api/speech/transcribe",
                headers={"Authorization": f"Bearer {token}"},
                data={"audio": (io.BytesIO(b"x" * 1024), "test.webm")},
                content_type="multipart/form-data",
            )
            self.assertEqual(res_unconf.status_code, 503)
            self.assertFalse(res_unconf.get_json()["stt_configured"])

        # Reject empty/tiny audio and invalid formats when configured
        with patch.object(ai_engine, "GROQ_API_KEY", "gsk_test_secret_12345"):
            res_empty = self.client.post(
                "/api/speech/transcribe",
                headers={"Authorization": f"Bearer {token}"},
                data={"audio": (io.BytesIO(b"tiny"), "test.webm")},
                content_type="multipart/form-data",
            )
            self.assertEqual(res_empty.status_code, 400)

            res_bad_ext = self.client.post(
                "/api/speech/transcribe",
                headers={"Authorization": f"Bearer {token}"},
                data={"audio": (io.BytesIO(b"x" * 1024), "evil.txt")},
                content_type="multipart/form-data",
            )
            self.assertEqual(res_bad_ext.status_code, 400)

            # Successful transcription of test phrases
            test_phrases = [
                "Python Flask backend developer.",
                "I want to learn full stack development.",
                "Explain PostgreSQL database.",
                "How does a REST API work?",
                "Create a roadmap for web development.",
                "What is the difference between frontend and backend?",
            ]
            for phrase in test_phrases:
                whisper_resp = MagicMock()
                whisper_resp.status_code = 200
                whisper_resp.json.return_value = {
                    "text": phrase,
                    "language": "english",
                    "duration": 2.4,
                    "segments": [{"no_speech_prob": 0.05}],
                }
                with patch("ai_engine.requests.post", return_value=whisper_resp):
                    res_ok = self.client.post(
                        "/api/speech/transcribe",
                        headers={"Authorization": f"Bearer {token}"},
                        data={"audio": (io.BytesIO(b"\x1a\x45\xdf\xa3" + b"\x00" * 1024), "voice.webm")},
                        content_type="multipart/form-data",
                    )
                    self.assertEqual(res_ok.status_code, 200)
                    body = res_ok.get_json()
                    self.assertEqual(body["text"], phrase)
                    self.assertEqual(body["provider"], "groq")
                    self.assertFalse(body["empty_speech"])

            # Silence hallucination suppression
            silent_resp = MagicMock()
            silent_resp.status_code = 200
            silent_resp.json.return_value = {
                "text": "Thank you.",
                "language": "english",
                "duration": 1.2,
                "segments": [{"no_speech_prob": 0.94}],
            }
            with patch("ai_engine.requests.post", return_value=silent_resp):
                res_sil = self.client.post(
                    "/api/speech/transcribe",
                    headers={"Authorization": f"Bearer {token}"},
                    data={"audio": (io.BytesIO(b"\x1a\x45\xdf\xa3" + b"\x00" * 1024), "silence.webm")},
                    content_type="multipart/form-data",
                )
                self.assertEqual(res_sil.status_code, 200)
                self.assertTrue(res_sil.get_json()["empty_speech"])
                self.assertEqual(res_sil.get_json()["text"], "")

    def test_05_context_aware_transcript_normalization(self):
        # Technical formatting/casing normalization works accurately
        self.assertEqual(
            ai_engine.normalize_technical_transcript("python flask back end developer"),
            "Python Flask backend developer",
        )
        self.assertEqual(
            ai_engine.normalize_technical_transcript("explain postgre sql data base and rest a p i"),
            "explain PostgreSQL database and REST API",
        )
        self.assertEqual(
            ai_engine.normalize_technical_transcript("learn java script and react js for front end developer"),
            "learn JavaScript and React for frontend developer",
        )
        # Ordinary English words MUST NOT be altered blindly
        self.assertEqual(
            ai_engine.normalize_technical_transcript("I attended a Python class for beginners"),
            "I attended a Python class for beginners",
        )
        self.assertEqual(
            ai_engine.normalize_technical_transcript("I will come back and finish later"),
            "I will come back and finish later",
        )
        self.assertEqual(
            ai_engine.normalize_technical_transcript("Sunflowers and an electric plug"),
            "Sunflowers and an electric plug",
        )

    # -----------------------------------------------------------------------
    # 4. Groq Built-in Browser Search & Unverified Fallback Notice Tests
    # -----------------------------------------------------------------------
    def test_06_groq_browser_search_and_unverified_fallback(self):
        reg, _ = self.register_user()
        token = reg["token"]

        self.assertTrue(web_search.needs_live_search("What is the latest version of Python?"))
        self.assertFalse(web_search.needs_live_search("Explain the previous answer in simpler language."))

        # Verify unsupported browser_search model is NOT sent to Groq
        with patch.object(ai_engine, "GROQ_SEARCH_MODEL", "llama-3.3-70b-versatile"):
            resolved = ai_engine._resolve_browser_search_models()
            self.assertEqual(resolved[0], "openai/gpt-oss-20b")
            self.assertNotIn("llama-3.3-70b-versatile", resolved)

        # Mock Groq `browser_search` success on openai/gpt-oss-20b with executed_tools citations
        search_resp = MagicMock()
        search_resp.status_code = 200
        search_resp.json.return_value = {
            "choices": [
                {
                    "message": {
                        "content": "The latest stable Python release series is Python 3.14.",
                        "executed_tools": [
                            {
                                "tool_name": "browser_search",
                                "search_results": {
                                    "results": [
                                        {
                                            "title": "Download Python | Python.org",
                                            "url": "https://www.python.org/downloads/",
                                            "snippet": "Latest stable Python downloads.",
                                        }
                                    ]
                                },
                            }
                        ],
                    }
                }
            ]
        }

        with patch.object(ai_engine, "AI_ENABLED", True), \
             patch.object(ai_engine, "AI_PROVIDER", "groq"), \
             patch.object(ai_engine, "GROQ_API_KEY", "gsk_test_secret_12345"), \
             patch.object(ai_engine, "GROQ_SEARCH_MODEL", "openai/gpt-oss-20b"), \
             patch("ai_engine.requests.post", return_value=search_resp) as mock_post:

            res = self.client.post(
                "/api/chat",
                headers={"Authorization": f"Bearer {token}"},
                json={"message": "What is the latest version of Python?"},
            )
            self.assertEqual(res.status_code, 200)
            data = res.get_json()
            self.assertEqual(data["mode"], "ai")
            self.assertEqual(data["intent"], "ai_search")
            self.assertTrue(data["live_verified"])
            self.assertIsNotNone(data["research"])
            self.assertEqual(data["research"]["provider"], "groq_browser_search")
            self.assertEqual(data["research"]["sources"][0]["link"], "https://www.python.org/downloads/")

            sent_payload = mock_post.call_args.kwargs["json"]
            self.assertEqual(sent_payload["model"], "openai/gpt-oss-20b")
            self.assertEqual(sent_payload["tools"], [{"type": "browser_search"}])

        # Verify fallback notice when live search is unavailable (no API key)
        with patch.object(ai_engine, "GROQ_API_KEY", ""):
            res_offline = self.client.post(
                "/api/chat",
                headers={"Authorization": f"Bearer {token}"},
                json={"message": "What is the latest version of Python?"},
            )
            self.assertEqual(res_offline.status_code, 200)
            offline_data = res_offline.get_json()
            self.assertFalse(offline_data["live_verified"])
            self.assertIn("not** been verified against live web sources", offline_data["reply"])

    def test_08_whisper_model_fallback_to_large_v3(self):
        reg, _ = self.register_user()
        token = reg["token"]

        resp_404 = MagicMock()
        resp_404.status_code = 404
        resp_404.json.return_value = {"error": {"message": "Model unavailable"}}

        resp_200 = MagicMock()
        resp_200.status_code = 200
        resp_200.json.return_value = {
            "text": "Explain PostgreSQL database.",
            "language": "english",
            "duration": 1.8,
            "segments": [{"no_speech_prob": 0.02}],
        }

        with patch.object(ai_engine, "GROQ_API_KEY", "gsk_test_secret_12345"), \
             patch.object(ai_engine, "GROQ_WHISPER_MODEL", "whisper-large-v3-turbo"), \
             patch("ai_engine.requests.post", side_effect=[resp_404, resp_200]) as mock_post:
            res = self.client.post(
                "/api/speech/transcribe",
                headers={"Authorization": f"Bearer {token}"},
                data={"audio": (io.BytesIO(b"\x1a\x45\xdf\xa3" + b"\x00" * 1024), "voice.webm")},
                content_type="multipart/form-data",
            )
            self.assertEqual(res.status_code, 200)
            body = res.get_json()
            self.assertEqual(body["model"], "whisper-large-v3")
            self.assertEqual(body["text"], "Explain PostgreSQL database.")
            self.assertEqual(mock_post.call_count, 2)

    # -----------------------------------------------------------------------
    # 5. Ten End-to-End Chatbot Prompts (Local Mode Verification)
    # -----------------------------------------------------------------------
    def test_07_ten_chatbot_questions_local_mode_and_persistence(self):
        reg, _ = self.register_user()
        token = reg["token"]
        session_id = f"ten_q_{uuid.uuid4().hex[:8]}"

        questions = [
            "What is Python?",
            "Explain Flask backend development.",
            "What is PostgreSQL?",
            "Explain the difference between frontend and backend.",
            "Create a roadmap for web development.",
            "What are the best skills to learn for a full-stack developer?",
            "Explain an API with an example.",
            "What is the latest version of Python?",
            "Give me a beginner-friendly career roadmap.",
            "Explain the previous answer in simpler language.",
        ]

        with patch.object(ai_engine, "GROQ_API_KEY", ""):
            for q in questions:
                res = self.client.post(
                    "/api/chat",
                    headers={"Authorization": f"Bearer {token}"},
                    json={"message": q, "session_id": session_id},
                )
                self.assertEqual(res.status_code, 200, f"Failed question: {q}")
                body = res.get_json()
                self.assertTrue(body["reply"] and len(body["reply"].strip()) > 10, f"Empty reply for: {q}")

        hist = self.client.get(
            f"/api/chat/history?session_id={session_id}",
            headers={"Authorization": f"Bearer {token}"},
        )
        self.assertEqual(hist.status_code, 200)
        msgs = hist.get_json()["messages"]
        self.assertEqual(len(msgs), 20)  # 10 user + 10 bot persisted in PostgreSQL

    # -----------------------------------------------------------------------
    # 6. Topic Isolation vs. Genuine Follow-Up Retention (Bug 3 & Bug 1)
    # -----------------------------------------------------------------------
    def test_09_topic_isolation_vs_followup_context(self):
        from knowledge import KnowledgeEngine

        # Follow-up classifier checks
        self.assertTrue(ai_engine.is_followup_question("What are its advantages?"))
        self.assertTrue(ai_engine.is_followup_question("Which technologies are used?"))
        self.assertTrue(ai_engine.is_followup_question("Explain the previous answer in simpler language."))

        self.assertFalse(ai_engine.is_followup_question("What is frontend development?"))
        self.assertFalse(ai_engine.is_followup_question("How do I create a professional resume?"))
        self.assertFalse(ai_engine.is_followup_question("Explain artificial intelligence."))
        self.assertFalse(ai_engine.is_followup_question("Create a learning roadmap for Python."))
        self.assertFalse(ai_engine.is_followup_question("What is the solar system?"))
        self.assertFalse(ai_engine.is_followup_question("Now explain machine learning."))
        self.assertFalse(ai_engine.is_followup_question("How do I prepare for an internship?"))
        self.assertFalse(ai_engine.is_followup_question("Explain what a variable is."))

        # Local KnowledgeEngine must NOT hijack unrelated topics into previous career ("Frontend")
        ke = KnowledgeEngine()
        sid = f"topic_iso_{uuid.uuid4().hex[:8]}"
        r1, t1, _ = ke.query("What is frontend development?", session_id=sid)
        self.assertIn("Frontend", r1)

        r2, t2, _ = ke.query("How do I create a professional resume?", session_id=sid)
        self.assertEqual(t2, "resume_template")
        self.assertNotIn("Frontend Developer", r2)

        r3, t3, _ = ke.query("Create a learning roadmap", session_id=sid)
        self.assertEqual(t3, "roadmap_overview")
        self.assertIn("Available Career Roadmaps", r3)

        r4, t4, _ = ke.query("Create a learning roadmap for Python.", session_id=sid)
        self.assertEqual(t4, "learning_roadmap")
        self.assertIn("Python", r4)

        r5, t5, _ = ke.query("What is the solar system?", session_id=sid)
        self.assertIsNone(r5)

    def test_10_chat_model_404_auto_fallback(self):
        reg, _ = self.register_user()
        token = reg["token"]

        resp_404 = MagicMock()
        resp_404.status_code = 404
        resp_404.json.return_value = {"error": {"message": "Model does not exist"}}

        resp_200 = MagicMock()
        resp_200.status_code = 200
        resp_200.json.return_value = {
            "choices": [{"message": {"content": "The solar system consists of the Sun and eight orbiting planets."}}]
        }

        with patch.object(ai_engine, "AI_ENABLED", True), \
             patch.object(ai_engine, "AI_PROVIDER", "groq"), \
             patch.object(ai_engine, "GROQ_API_KEY", "gsk_test_secret_12345"), \
             patch.object(ai_engine, "GROQ_CHAT_MODEL", "nonexistent-model"), \
             patch("ai_engine.requests.post", side_effect=[resp_404, resp_200]) as mock_post:
            res = self.client.post(
                "/api/chat",
                headers={"Authorization": f"Bearer {token}"},
                json={"message": "What is the solar system?"},
            )
            self.assertEqual(res.status_code, 200)
            data = res.get_json()
            self.assertEqual(data["mode"], "ai")
            self.assertIn("Sun", data["reply"])
            self.assertEqual(mock_post.call_count, 2)

    def test_11_project_structure_and_fallback_sanity(self):
        project_root = os.path.abspath(os.path.join(BASE_DIR, ".."))
        expected_paths = [
            os.path.join(project_root, "backend", "app.py"),
            os.path.join(project_root, "backend", ".env"),
            os.path.join(project_root, "frontend", "index.html"),
            os.path.join(project_root, "frontend", "css", "style.css"),
            os.path.join(project_root, "frontend", "js", "auth.js"),
            os.path.join(project_root, "frontend", "js", "script.js"),
            os.path.join(project_root, "frontend", "js", "quiz.js"),
            os.path.join(project_root, "docs", "README.md"),
            os.path.join(project_root, "docs", "TEST_REPORT.md"),
            os.path.join(project_root, "tests", "test_carrevo_complete.py"),
            os.path.join(project_root, "tests", "test_auth_postgres.py"),
            os.path.join(project_root, "tests", "test_groq_voice_stability.py"),
        ]
        for p in expected_paths:
            self.assertTrue(os.path.isfile(p), f"Expected file missing: {p}")

        # Ensure unhelpful fallback string is gone
        import json
        with open(os.path.join(project_root, "backend", "intents.json"), "r", encoding="utf-8") as f:
            intents = json.load(f)["intents"]
        fb = next((i for i in intents if i["tag"] == "fallback"), None)
        self.assertIsNotNone(fb)
        self.assertNotIn("Let me look that up for you.", fb["responses"])


if __name__ == "__main__":
    unittest.main(verbosity=2)
