import ai_engine


class FakeResponse:
    def __init__(self, status_code, payload):
        self.status_code = status_code
        self.payload = payload

    def json(self):
        return self.payload


def test_google_api_key_alias_is_used_for_gemini(monkeypatch):
    monkeypatch.setattr(ai_engine, "GEMINI_API_KEY", "")
    monkeypatch.setenv("GEMINI_API_KEY", "")
    monkeypatch.setenv("GOOGLE_API_KEY", "test-gemini-key")
    monkeypatch.setattr(
        ai_engine.requests,
        "post",
        lambda *args, **kwargs: FakeResponse(
            200,
            {"candidates": [{"content": {"parts": [{"text": "Live answer"}, {"text": "continued"}]}}]},
        ),
    )

    reply, error = ai_engine._generate_with_gemini("Explain a new topic")

    assert reply == "Live answer\ncontinued"
    assert error is None


def test_gemini_selection_does_not_silently_switch_to_groq(monkeypatch):
    monkeypatch.setattr(ai_engine, "AI_PROVIDER", "gemini")
    monkeypatch.setattr(ai_engine, "GEMINI_API_KEY", "")
    monkeypatch.setattr(ai_engine, "GROQ_API_KEY", "groq-key")
    monkeypatch.delenv("GEMINI_API_KEY", raising=False)
    monkeypatch.delenv("GOOGLE_API_KEY", raising=False)

    assert ai_engine._get_provider() == "gemini"
    assert ai_engine.is_ai_configured() is False


def test_gemini_api_error_is_returned_without_exposing_key(monkeypatch):
    monkeypatch.setattr(ai_engine, "GEMINI_API_KEY", "test-gemini-key")
    monkeypatch.setattr(
        ai_engine.requests,
        "post",
        lambda *args, **kwargs: FakeResponse(
            403, {"error": {"message": "API key not authorized"}}
        ),
    )

    reply, error = ai_engine._generate_with_gemini("Explain a new topic")

    assert reply is None
    assert error == "Gemini API returned HTTP 403: API key not authorized"


def test_gemini_search_enables_google_grounding_and_returns_sources(monkeypatch):
    monkeypatch.setattr(ai_engine, "AI_PROVIDER", "gemini")
    monkeypatch.setattr(ai_engine, "AI_ENABLED", True)
    monkeypatch.setattr(ai_engine, "GEMINI_API_KEY", "test-gemini-key")
    captured = {}

    def fake_post(url, **kwargs):
        captured.update(kwargs)
        return FakeResponse(
            200,
            {
                "candidates": [{
                    "content": {"parts": [{"text": "A current answer."}]},
                    "groundingMetadata": {
                        "groundingChunks": [
                            {"web": {"uri": "https://example.com/news", "title": "Example News"}}
                        ]
                    },
                }]
            },
        )

    monkeypatch.setattr(ai_engine.requests, "post", fake_post)

    reply, sources, model, error = ai_engine.generate_gemini_search_response(
        "What is the latest news?"
    )

    assert reply == "A current answer."
    assert sources == [{
        "title": "Example News",
        "link": "https://example.com/news",
        "snippet": "",
    }]
    assert model == ai_engine.GEMINI_MODEL
    assert error is None
    assert captured["json"]["tools"] == [{"google_search": {}}]
    assert captured["headers"]["x-goog-api-key"] == "test-gemini-key"
