import json

import app as app_module
import auth
import db
import pytest


def test_quiz_topic_filter_and_submission_use_selected_questions():
    client = app_module.app.test_client()

    response = client.get("/api/quiz?skill_tag=python")

    assert response.status_code == 200
    questions = response.get_json()["questions"]
    assert len(questions) == 1
    assert questions[0]["skill_tag"] == "python"

    submitted = client.post(
        "/api/quiz/submit",
        json={"skill_tag": "python", "answers": {str(questions[0]["id"]): "b"}},
    )

    assert submitted.status_code == 200
    result = submitted.get_json()
    assert result["total"] == 1
    assert result["score"] == 1
    assert result["percentage"] == 100


def test_quiz_rejects_unknown_topics():
    client = app_module.app.test_client()

    assert client.get("/api/quiz?skill_tag=not-a-topic").status_code == 404
    assert client.post(
        "/api/quiz/submit",
        json={"skill_tag": "not-a-topic", "answers": {}},
    ).status_code == 400


def test_generated_quiz_keeps_answer_key_server_side_and_prevents_reuse(monkeypatch):
    payload = {
        "questions": [
            {
                "question": "Which practice protects patient confidentiality?",
                "options": {
                    "a": "Share records freely",
                    "b": "Use approved access only",
                    "c": "Post details publicly",
                    "d": "Leave records unattended",
                },
                "correct": "b",
                "explanation": "Access should be limited to authorized purposes.",
            }
        ]
    }
    monkeypatch.setattr(app_module.ai_engine, "is_ai_configured", lambda: True)
    monkeypatch.setattr(
        app_module.ai_engine,
        "generate_ai_response",
        lambda *_args, **_kwargs: (json.dumps(payload), None),
    )
    client = app_module.app.test_client()

    generated = client.post(
        "/api/quiz/generate",
        json={"topic": "healthcare ethics", "difficulty": "beginner", "count": 1},
    )

    assert generated.status_code == 200
    data = generated.get_json()
    assert "correct" not in data["questions"][0]
    assert "explanation" not in data["questions"][0]
    result = client.post(
        "/api/quiz/submit",
        json={"quiz_id": data["quiz_id"], "answers": {"1": "b"}},
    )
    assert result.status_code == 200
    assert result.get_json()["score"] == 1
    assert result.get_json()["breakdown"][0]["explanation"] == payload["questions"][0]["explanation"]
    repeated = client.post(
        "/api/quiz/submit",
        json={"quiz_id": data["quiz_id"], "answers": {"1": "b"}},
    )
    assert repeated.status_code == 409


def test_generated_quiz_rejects_invalid_provider_output(monkeypatch):
    monkeypatch.setattr(app_module.ai_engine, "is_ai_configured", lambda: True)
    monkeypatch.setattr(
        app_module.ai_engine,
        "generate_ai_response",
        lambda *_args, **_kwargs: ('{"questions":[]}', None),
    )

    response = app_module.app.test_client().post(
        "/api/quiz/generate",
        json={"topic": "accounting", "difficulty": "intermediate", "count": 2},
    )

    assert response.status_code == 502
    assert "invalid quiz" in response.get_json()["error"].lower()


def test_custom_roadmap_uses_provider_and_marks_known_skills(monkeypatch):
    import db

    roadmap = {
        "estimated_duration": "8 weeks",
        "roadmap": [
            {"level": "beginner", "phase": "Foundations", "skill": "Foundations", "topics": ["Core concepts"]},
            {"level": "intermediate", "phase": "Practice", "skill": "Applied practice", "topics": ["Case studies"]},
            {"level": "advanced", "phase": "Specialization", "skill": "Advanced practice", "topics": ["Capstone"]},
        ],
        "portfolio_projects": [],
    }
    monkeypatch.setattr(db, "fetch_career_paths", lambda: [])
    monkeypatch.setattr(app_module.knowledge_engine, "find_matching_roadmap", lambda _career: None)
    monkeypatch.setattr(app_module.ai_engine, "is_ai_configured", lambda: True)
    monkeypatch.setattr(
        app_module.ai_engine,
        "generate_ai_response",
        lambda *_args, **_kwargs: (json.dumps(roadmap), None),
    )

    response = app_module.app.test_client().post(
        "/api/learning-roadmap",
        json={"career": "Classical Music Educator", "skills": ["Foundations"]},
    )

    assert response.status_code == 200
    result = response.get_json()
    assert result["roadmap"][0]["status"] == "Completed"
    assert result["roadmap"][0]["level"] == "beginner"
    assert result["roadmap"][1]["status"] == "Not Started"


def test_course_detail_includes_matching_career_opportunities():
    client = app_module.app.test_client()

    response = client.get("/api/courses/python")

    assert response.status_code == 200
    payload = response.get_json()
    assert payload["course"]["id"] == "python"
    assert payload["career_opportunities"]
    assert all(career["matching_skills"] for career in payload["career_opportunities"])


@pytest.mark.parametrize(
    "path,page",
    [
        ("/", "chat"),
        ("/index.html", "chat"),
        ("/roadmaps.html", "roadmaps"),
        ("/resume.html", "resume"),
        ("/courses.html", "courses"),
        ("/quiz.html", "quiz"),
    ],
)
def test_dedicated_pages_are_available_at_direct_urls(path, page):
    response = app_module.app.test_client().get(path)

    assert response.status_code == 200
    assert f'data-page="{page}"'.encode() in response.data


def test_legacy_assessment_url_redirects_to_unified_quiz():
    response = app_module.app.test_client().get("/assessment.html")

    assert response.status_code == 302
    assert response.headers["Location"] == "/quiz.html?mode=assessment"


@pytest.mark.parametrize(
    "query,expected_name",
    [
        ("Python", "Python Programming"),
        ("Nursing", "Nurse"),
        ("Accounting", "Chartered Accountant"),
        ("Fashion Designing", "Fashion Designer"),
        ("Digital Marketing", "Marketing Manager"),
        ("Teaching", "Teacher / Professor"),
        ("Healthcare", "Psychologist / Counselor"),
    ],
)
def test_course_search_finds_local_courses_and_nontechnical_careers(monkeypatch, query, expected_name):
    monkeypatch.setattr(db, "fetch_career_paths", lambda: [])

    response = app_module.app.test_client().get("/api/courses/search", query_string={"q": query})

    assert response.status_code == 200
    data = response.get_json()
    assert data["local"] is True
    assert expected_name in [result["name"] for result in data["results"]]


def test_course_catalog_suggestions_include_local_nontechnical_skills():
    response = app_module.app.test_client().get("/api/courses")

    assert response.status_code == 200
    suggestions = {value.casefold() for value in response.get_json()["suggestions"]}
    assert "nursing" in suggestions
    assert "accounting" in suggestions
    assert "fashion designer" in suggestions
    assert "teaching" in suggestions


@pytest.mark.parametrize("query", ["BCA", "B.Ed", "Custom marine biology"])
def test_course_search_uses_configured_live_search_for_custom_topics(monkeypatch, query):
    monkeypatch.setattr(db, "fetch_career_paths", lambda: [])
    monkeypatch.setattr(
        app_module.ai_engine,
        "get_ai_status",
        lambda: {"configured_provider": "gemini"},
    )
    monkeypatch.setattr(app_module.ai_engine, "is_gemini_google_search_configured", lambda: True)
    prompts = []

    def fake_search(prompt):
        prompts.append(prompt)
        return (
            "Introduction: verified guide.\nSubjects: sourced curriculum.",
            [{"title": "Official course information", "link": "https://example.edu/course", "snippet": "Official source"}],
            "test-model",
            None,
        )

    monkeypatch.setattr(app_module.ai_engine, "generate_gemini_search_response", fake_search)

    response = app_module.app.test_client().get("/api/courses/search", query_string={"q": query})

    assert response.status_code == 200
    data = response.get_json()
    assert data["local"] is False
    assert data["query"] == query
    assert data["verified"] is True
    assert data["sources"][0]["link"] == "https://example.edu/course"
    assert query in prompts[0]


def test_course_search_reports_unavailable_provider_without_fake_results(monkeypatch):
    monkeypatch.setattr(db, "fetch_career_paths", lambda: [])
    monkeypatch.setattr(
        app_module.ai_engine,
        "get_ai_status",
        lambda: {"configured_provider": "gemini"},
    )
    monkeypatch.setattr(app_module.ai_engine, "is_gemini_google_search_configured", lambda: False)
    monkeypatch.setattr(app_module.ai_engine, "is_ai_configured", lambda: False)
    monkeypatch.setattr(app_module.web_search, "is_google_configured", lambda: False)

    response = app_module.app.test_client().get(
        "/api/courses/search", query_string={"q": "Custom marine biology"}
    )

    assert response.status_code == 503
    assert "unavailable" in response.get_json()["error"].lower()


def _authenticated_headers(monkeypatch, user_id):
    monkeypatch.setattr(db, "get_user_token_version", lambda _user_id: 0)
    token = auth.generate_token(user_id, f"user-{user_id}", token_version=0)
    return {"Authorization": f"Bearer {token}"}


def test_delete_conversation_uses_authenticated_owner_and_selected_session(monkeypatch):
    captured = {}
    owner_id = 731
    session_id = "conversation-to-delete"
    monkeypatch.setattr(
        db,
        "delete_conversation",
        lambda user_id, selected_session_id: captured.update(
            user_id=user_id, session_id=selected_session_id
        ) or (user_id == owner_id and selected_session_id == session_id),
    )

    response = app_module.app.test_client().delete(
        "/api/chat/conversations",
        query_string={"session_id": session_id},
        headers=_authenticated_headers(monkeypatch, owner_id),
    )

    assert response.status_code == 200
    assert response.get_json()["deleted"] is True
    assert captured == {"user_id": owner_id, "session_id": session_id}


def test_delete_conversation_cannot_delete_another_users_session(monkeypatch):
    owner_id = 731
    requested_session_id = "private-session"
    monkeypatch.setattr(
        db,
        "delete_conversation",
        lambda user_id, session_id: user_id == owner_id and session_id == requested_session_id,
    )

    response = app_module.app.test_client().delete(
        "/api/chat/conversations",
        query_string={"session_id": requested_session_id},
        headers=_authenticated_headers(monkeypatch, owner_id + 1),
    )

    assert response.status_code == 404
    assert "not found" in response.get_json()["error"].lower()


def test_delete_conversation_returns_clear_error_on_database_failure(monkeypatch):
    monkeypatch.setattr(
        db,
        "delete_conversation",
        lambda *_args: (_ for _ in ()).throw(RuntimeError("database detail")),
    )

    response = app_module.app.test_client().delete(
        "/api/chat/conversations",
        query_string={"session_id": "conversation-to-delete"},
        headers=_authenticated_headers(monkeypatch, 731),
    )

    assert response.status_code == 500
    assert response.get_json()["error"] == "Could not delete the conversation. Please try again."


def test_delete_conversation_database_query_is_owner_scoped(monkeypatch):
    import db as database_module

    class FakeCursor:
        def __init__(self):
            self.query = ""
            self.parameters = None

        def __enter__(self):
            return self

        def __exit__(self, *_args):
            return False

        def execute(self, query, parameters):
            self.query = query
            self.parameters = parameters

        def fetchone(self):
            return (42,)

    class FakeConnection:
        def __init__(self):
            self.fake_cursor = FakeCursor()
            self.committed = False

        def cursor(self):
            return self.fake_cursor

        def commit(self):
            self.committed = True

        def rollback(self):
            raise AssertionError("Unexpected rollback")

        def close(self):
            pass

    connection = FakeConnection()
    monkeypatch.setattr(database_module, "get_connection", lambda: connection)

    assert database_module.delete_conversation(731, "private-session") is True
    assert "DELETE FROM conversations" in connection.fake_cursor.query
    assert "WHERE user_id = %s AND session_id = %s" in connection.fake_cursor.query
    assert connection.fake_cursor.parameters == (731, "private-session")
    assert connection.committed is True
