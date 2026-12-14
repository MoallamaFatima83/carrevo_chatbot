"""
Carrevo Complete Automated Test Suite.
Verifies all functional areas: Auth, Database, Scoped History, Dual-Mode Chatbot,
Knowledge Engine, Career Recommendations, Interactive Roadmaps & Progress Tracking,
Static Asset Serving, and Error Handling.
"""

import os
import sys
import secrets
import unittest
import uuid
from unittest.mock import patch

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
BACKEND_DIR = os.path.abspath(os.path.join(BASE_DIR, "..", "backend"))
sys.path.insert(0, BACKEND_DIR)

from app import app
from db import get_connection, save_roadmap_step_progress, fetch_user_roadmap_progress
from knowledge import KnowledgeEngine
import ai_engine


class CarrevoPlatformTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        app.config["TESTING"] = True
        cls.app = app
        cls.knowledge = KnowledgeEngine()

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
        username = f"test_{suffix}"
        email = f"user_{suffix}@example.test"
        password = "SecurePassword123!"
        self.created_emails.append(email)
        res = self.client.post(
            "/api/auth/register",
            json={"username": username, "email": email, "password": password}
        )
        self.assertEqual(res.status_code, 201, res.get_json())
        data = res.get_json()
        return data["token"], data["user"], password

    # -----------------------------------------------------------------------
    # 1. Health & Configuration Tests
    # -----------------------------------------------------------------------
    def test_01_health_and_mode_status(self):
        res = self.client.get("/api/health")
        self.assertEqual(res.status_code, 200)
        data = res.get_json()
        self.assertEqual(data["status"], "ok")
        self.assertIn("ai_status", data)
        self.assertIn("mode", data["ai_status"])

    def test_02_ai_status_endpoint(self):
        res = self.client.get("/api/ai/status")
        self.assertEqual(res.status_code, 200)
        data = res.get_json()
        self.assertIn("ai_enabled", data)
        self.assertIn("mode", data)
        # Should not expose any secret keys
        self.assertNotIn("GEMINI_API_KEY", data)

    # -----------------------------------------------------------------------
    # 2. Authentication & Authorization Tests
    # -----------------------------------------------------------------------
    def test_03_registration_login_logout_flow(self):
        # Register
        token, user, password = self.register_user()
        self.assertTrue(token)
        self.assertTrue(user["id"])

        # Duplicate email registration rejected with 409
        dup_res = self.client.post(
            "/api/auth/register",
            json={"username": f"other_{uuid.uuid4().hex[:6]}", "email": user["email"], "password": password}
        )
        self.assertEqual(dup_res.status_code, 409)

        # Duplicate username rejected with 409
        dup_user_res = self.client.post(
            "/api/auth/register",
            json={"username": user["username"], "email": f"diff_{uuid.uuid4().hex[:6]}@example.test", "password": password}
        )
        self.assertEqual(dup_user_res.status_code, 409)

        # Short password rejected with 400
        short_pwd_res = self.client.post(
            "/api/auth/register",
            json={"username": f"u_{uuid.uuid4().hex[:6]}", "email": f"e_{uuid.uuid4().hex[:6]}@example.test", "password": "123"}
        )
        self.assertEqual(short_pwd_res.status_code, 400)

        # Login with correct password
        login_res = self.client.post(
            "/api/auth/login",
            json={"email": user["email"], "password": password}
        )
        self.assertEqual(login_res.status_code, 200)
        login_token = login_res.get_json()["token"]

        # Login with incorrect password
        bad_login = self.client.post(
            "/api/auth/login",
            json={"email": user["email"], "password": "wrong-password"}
        )
        self.assertEqual(bad_login.status_code, 401)

        # Protected chat history accessible with token
        hist_res = self.client.get("/api/chat/history", headers={"Authorization": f"Bearer {login_token}"})
        self.assertEqual(hist_res.status_code, 200)

        # Logout
        logout_res = self.client.post("/api/auth/logout", headers={"Authorization": f"Bearer {login_token}"})
        self.assertEqual(logout_res.status_code, 200)

        # Token is revoked after logout
        post_logout_res = self.client.get("/api/chat/history", headers={"Authorization": f"Bearer {login_token}"})
        self.assertEqual(post_logout_res.status_code, 401)

    # -----------------------------------------------------------------------
    # 3. Chat, Scoped History, and Dual-Mode Knowledge Tests
    # -----------------------------------------------------------------------
    def test_04_chat_and_user_scoped_history(self):
        token_a, user_a, _ = self.register_user()
        token_b, user_b, _ = self.register_user()

        msg_a = "User A private career question about Python"
        msg_b = "User B private career question about Frontend"

        # User A chats
        res_a = self.client.post(
            "/api/chat",
            headers={"Authorization": f"Bearer {token_a}"},
            json={"message": msg_a}
        )
        self.assertEqual(res_a.status_code, 200)
        data_a = res_a.get_json()
        self.assertTrue(data_a["reply"])

        # User B chats
        res_b = self.client.post(
            "/api/chat",
            headers={"Authorization": f"Bearer {token_b}"},
            json={"message": msg_b}
        )
        self.assertEqual(res_b.status_code, 200)

        # Check history scoping: A must only see A's messages, B only B's
        hist_a = self.client.get("/api/chat/history", headers={"Authorization": f"Bearer {token_a}"}).get_json()
        hist_b = self.client.get("/api/chat/history", headers={"Authorization": f"Bearer {token_b}"}).get_json()

        messages_a = [m["message_text"] for m in hist_a["messages"]]
        messages_b = [m["message_text"] for m in hist_b["messages"]]

        self.assertIn(msg_a, messages_a)
        self.assertNotIn(msg_b, messages_a)

        self.assertIn(msg_b, messages_b)
        self.assertNotIn(msg_a, messages_b)

    # -----------------------------------------------------------------------
    # 4. Comprehensive Knowledge & Query Variety Tests
    # -----------------------------------------------------------------------
    def test_05_knowledge_engine_queries(self):
        token, _, _ = self.register_user()
        test_queries = [
            ("Teach me Python", ["Python", "syntax"]),
            ("I want to learn Python from zero", ["Python", "Beginner"]),
            ("Give me a Python course", ["Python", "Level 1"]),
            ("What should I study in Python?", ["Python", "Topics"]),
            ("Make a Python roadmap", ["Roadmap", "Step"]),
            ("How can I become a Python developer?", ["Python Developer", "Responsibilities"]),
            ("Resume tips for beginners", ["Resume", "Google XYZ Formula"]),
            ("Interview preparation tips", ["STAR", "Interview"]),
            ("What does a Data Analyst do?", ["Data Analyst", "Skills"]),
            ("What is SQL?", ["SQL", "Relational"]),
            ("Explain React hooks", ["React", "Component"]),
        ]

        with patch.object(ai_engine, "AI_ENABLED", False):
            for query_text, expected_keywords in test_queries:
                res = self.client.post(
                    "/api/chat",
                    headers={"Authorization": f"Bearer {token}"},
                    json={"message": query_text}
                )
                self.assertEqual(res.status_code, 200, f"Query '{query_text}' failed")
                data = res.get_json()
                self.assertTrue(data["reply"], f"No reply for '{query_text}'")
                for kw in expected_keywords:
                    self.assertIn(
                        kw.lower(),
                        data["reply"].lower(),
                        f"Keyword '{kw}' missing from response to '{query_text}'"
                    )

    # -----------------------------------------------------------------------
    # 5. Career Recommendation Engine Tests
    # -----------------------------------------------------------------------
    def test_06_career_recommendations(self):
        token, _, _ = self.register_user()
        res = self.client.post(
            "/api/chat",
            headers={"Authorization": f"Bearer {token}"},
            json={"message": "I know python, sql, and excel. Recommend a career for me."}
        )
        self.assertEqual(res.status_code, 200)
        data = res.get_json()
        self.assertTrue(len(data["recommendations"]) > 0)
        top_rec = data["recommendations"][0]
        self.assertIn("title", top_rec)
        self.assertIn("match_score", top_rec)
        self.assertIn("matched_skills", top_rec)

    # -----------------------------------------------------------------------
    # 6. Interactive Roadmaps & Progress Tracking Tests
    # -----------------------------------------------------------------------
    def test_07_roadmap_generation_and_progress_saving(self):
        token, user, _ = self.register_user()

        # Generate roadmap
        rm_res = self.client.post(
            "/api/learning-roadmap",
            headers={"Authorization": f"Bearer {token}"},
            json={"career": "Python Developer", "skills": ["python"]}
        )
        self.assertEqual(rm_res.status_code, 200)
        rm_data = rm_res.get_json()
        self.assertEqual(rm_data["career"], "Python Developer")
        self.assertTrue(len(rm_data["roadmap"]) >= 4)

        # Save step progress to PostgreSQL
        save_res = self.client.post(
            "/api/learning-roadmap/progress",
            headers={"Authorization": f"Bearer {token}"},
            json={
                "career": "Python Developer",
                "step_index": 1,
                "skill": "python fundamentals",
                "status": "Completed"
            }
        )
        self.assertEqual(save_res.status_code, 200)

        # Fetch progress from PostgreSQL
        get_res = self.client.get(
            "/api/learning-roadmap/progress?career=Python Developer",
            headers={"Authorization": f"Bearer {token}"}
        )
        self.assertEqual(get_res.status_code, 200)
        prog_records = get_res.get_json()["progress"]
        self.assertTrue(len(prog_records) >= 1)
        self.assertEqual(prog_records[0]["skill"], "python fundamentals")
        self.assertEqual(prog_records[0]["status"], "Completed")

        # Regenerate roadmap: Step 1 should now reflect "Completed" from DB!
        rm_res2 = self.client.post(
            "/api/learning-roadmap",
            headers={"Authorization": f"Bearer {token}"},
            json={"career": "Python Developer", "skills": []}
        )
        self.assertEqual(rm_res2.status_code, 200)
        step1 = rm_res2.get_json()["roadmap"][0]
        self.assertEqual(step1["status"], "Completed")

    # -----------------------------------------------------------------------
    # 7. Courses and Careers Exploration APIs
    # -----------------------------------------------------------------------
    def test_08_courses_and_careers_apis(self):
        # List courses
        c_res = self.client.get("/api/courses")
        self.assertEqual(c_res.status_code, 200)
        courses = c_res.get_json()["courses"]
        self.assertTrue(len(courses) >= 30, f"Expected at least 30 courses, found {len(courses)}")

        # Get course detail
        c_detail = self.client.get("/api/courses/python")
        self.assertEqual(c_detail.status_code, 200)
        self.assertIn("beginner", c_detail.get_json()["course"])

        # List careers
        car_res = self.client.get("/api/careers")
        self.assertEqual(car_res.status_code, 200)
        careers = car_res.get_json()["careers"]
        self.assertTrue(len(careers) >= 15, f"Expected at least 15 careers, found {len(careers)}")

    # -----------------------------------------------------------------------
    # 8. Static Frontend Serving via Flask
    # -----------------------------------------------------------------------
    def test_09_static_frontend_assets(self):
        pages = ["/", "/login.html", "/register.html", "/css/style.css", "/js/script.js", "/js/auth.js", "/js/quiz.js"]
        for p in pages:
            res = self.client.get(p)
            self.assertEqual(res.status_code, 200, f"Page {p} returned {res.status_code}")
            self.assertTrue(len(res.data) > 0)

    # -----------------------------------------------------------------------
    # 9. Sidebar Conversations & Session History Filtering Tests
    # -----------------------------------------------------------------------
    def test_10_conversations_and_session_history(self):
        token, user, _ = self.register_user()
        session_1 = f"session_1_{uuid.uuid4().hex[:6]}"
        session_2 = f"session_2_{uuid.uuid4().hex[:6]}"

        # Chat in session 1
        res1 = self.client.post(
            "/api/chat",
            headers={"Authorization": f"Bearer {token}"},
            json={"message": "First message in session 1", "session_id": session_1}
        )
        self.assertEqual(res1.status_code, 200)

        # Chat in session 2
        res2 = self.client.post(
            "/api/chat",
            headers={"Authorization": f"Bearer {token}"},
            json={"message": "Second message in session 2", "session_id": session_2}
        )
        self.assertEqual(res2.status_code, 200)

        # Test /api/chat/conversations
        conv_res = self.client.get(
            "/api/chat/conversations",
            headers={"Authorization": f"Bearer {token}"}
        )
        self.assertEqual(conv_res.status_code, 200)
        convs = conv_res.get_json()["conversations"]
        self.assertTrue(len(convs) >= 2)
        session_ids = [c["session_id"] for c in convs]
        self.assertIn(session_1, session_ids)
        self.assertIn(session_2, session_ids)

        # Test session-filtered history
        hist1 = self.client.get(
            f"/api/chat/history?session_id={session_1}",
            headers={"Authorization": f"Bearer {token}"}
        ).get_json()["messages"]
        msgs1 = [m["message_text"] for m in hist1]
        self.assertIn("First message in session 1", msgs1)
        self.assertNotIn("Second message in session 2", msgs1)

    # -----------------------------------------------------------------------
    # 10. Skills Quiz Endpoints
    # -----------------------------------------------------------------------
    def test_11_skills_quiz_flow(self):
        # GET quiz questions
        quiz_res = self.client.get("/api/quiz")
        self.assertEqual(quiz_res.status_code, 200)
        questions = quiz_res.get_json()["questions"]
        self.assertTrue(len(questions) >= 5)

        # Submit answers
        submit_res = self.client.post(
            "/api/quiz/submit",
            json={"answers": {"1": "b", "2": "c", "3": "a", "4": "c", "5": "a"}}
        )
        self.assertEqual(submit_res.status_code, 200)
        result = submit_res.get_json()
        self.assertEqual(result["score"], 5)
        self.assertEqual(result["percentage"], 100.0)
        self.assertTrue(len(result["breakdown"]) == 5)

    # -----------------------------------------------------------------------
    # 11. Indian Rupee (₹) Salary Formatting Verification
    # -----------------------------------------------------------------------
    def test_12_indian_rupee_salaries(self):
        car_res = self.client.get("/api/careers")
        self.assertEqual(car_res.status_code, 200)
        careers = car_res.get_json()["careers"]
        for c in careers:
            sal = c.get("avg_salary_range", "")
            self.assertNotIn("$", sal, f"Career '{c.get('title')}' still has USD salary: {sal}")
            self.assertTrue("₹" in sal or "LPA" in sal or "Varies" in sal, f"Expected INR format for {c.get('title')}, got {sal}")

    # -----------------------------------------------------------------------
    # 12. Skill Assessment & Gap Analysis via Chat
    # -----------------------------------------------------------------------
    def test_13_skill_assessment_intent(self):
        token, _, _ = self.register_user()
        with patch.object(ai_engine, "AI_ENABLED", False):
            res = self.client.post(
                "/api/chat",
                headers={"Authorization": f"Bearer {token}"},
                json={"message": "Assess my skills: Python, SQL, Excel"}
            )
        self.assertEqual(res.status_code, 200)
        data = res.get_json()
        self.assertEqual(data["intent"], "skill_assessment")
        self.assertIn("🎯 Personalised Skill Assessment", data["reply"])
        self.assertTrue(len(data.get("recommendations", [])) > 0)
        # Verify known & missing skills are identified in the response
        self.assertIn("Skills You Have", data["reply"])
        self.assertIn("Skills to Learn Next", data["reply"])

    # -----------------------------------------------------------------------
    # 13. Role-Specific Technical Interview Q&A
    # -----------------------------------------------------------------------
    def test_14_role_specific_technical_interview(self):
        token, _, _ = self.register_user()
        with patch.object(ai_engine, "AI_ENABLED", False):
            res = self.client.post(
                "/api/chat",
                headers={"Authorization": f"Bearer {token}"},
                json={"message": "Technical interview questions for Python"}
            )
        self.assertEqual(res.status_code, 200)
        data = res.get_json()
        self.assertEqual(data["intent"], "interview_tips")
        self.assertIn("Technical Questions & Answers — Python", data["reply"])
        self.assertIn("GIL", data["reply"])

    # -----------------------------------------------------------------------
    # 14. Fresher Resume Generation with Placeholders
    # -----------------------------------------------------------------------
    def test_15_fresher_resume_template(self):
        token, _, _ = self.register_user()
        with patch.object(ai_engine, "AI_ENABLED", False):
            res = self.client.post(
                "/api/chat",
                headers={"Authorization": f"Bearer {token}"},
                json={"message": "Generate fresher resume for Python Developer"}
            )
        self.assertEqual(res.status_code, 200)
        data = res.get_json()
        self.assertEqual(data["intent"], "resume_template")
        self.assertIn("Fresher Resume Template — Python Developer", data["reply"])
        self.assertIn("[YOUR FULL NAME]", data["reply"])
        self.assertIn("Never fabricate", data["reply"])

    # -----------------------------------------------------------------------
    # 15. Quiz Intent Trigger
    # -----------------------------------------------------------------------
    def test_16_quiz_intent_trigger(self):
        token, _, _ = self.register_user()
        res = self.client.post(
            "/api/chat",
            headers={"Authorization": f"Bearer {token}"},
            json={"message": "Quiz me on Python"}
        )
        self.assertEqual(res.status_code, 200)
        data = res.get_json()
        self.assertEqual(data["intent"], "quiz_intent")
        self.assertIn("Interactive Skills Quiz", data["reply"])


if __name__ == "__main__":
    unittest.main(verbosity=2)
