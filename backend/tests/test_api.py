from types import SimpleNamespace

import pytest
from fastapi.testclient import TestClient
from app.main import app
from app.schemas import ChatRequest
from app.mock_responder import mock_reply
from app.tones import build_system_prompt

client = TestClient(app)


def test_health_and_tones():
    assert client.get("/api/health").json() == {"status": "ok"}
    assert "eli5" in client.get("/api/tones").json()


def test_stream(monkeypatch):
    monkeypatch.setenv("MOCK_MODE", "true")
    response = client.post(
        "/api/chat",
        json={
            "messages": [{"role": "user", "content": "What is an API?"}],
            "tone": "eli5",
        },
    )
    assert response.status_code == 200
    assert "text/event-stream" in response.headers["content-type"]
    assert "restaurant" in response.text
    assert "data: [DONE]" in response.text


def test_tones_and_length():
    def request(tone, length):
        return ChatRequest(
            messages=[{"role": "user", "content": "What is an API?"}],
            tone=tone,
            length=length,
        )

    assert mock_reply(request("sarcastic", "short")) != mock_reply(
        request("professional", "short")
    )
    assert len(mock_reply(request("eli5", "long"))) > len(
        mock_reply(request("eli5", "short"))
    )
    custom = ChatRequest(
        messages=[{"role": "user", "content": "Hi"}],
        tone="custom",
        custom_instruction="Use poetry",
    )
    assert "Use poetry" in build_system_prompt(custom)


def test_invalid_request():
    assert client.post("/api/chat", json={"messages": []}).status_code == 422


def test_sad_tone(monkeypatch):
    monkeypatch.setenv("MOCK_MODE", "true")
    request = ChatRequest(
        messages=[{"role": "user", "content": "What is an API?"}], tone="sad"
    )
    assert "calm warmth and empathy" in build_system_prompt(request)
    assert "one step at a time" in mock_reply(request)
    response = client.post("/api/chat", json=request.model_dump())
    assert response.status_code == 200
    assert "manageable" not in response.text
    assert "step" in response.text
    assert "data: [DONE]" in response.text
    generic = ChatRequest(
        messages=[{"role": "user", "content": "Explain a concept"}], tone="sad"
    )
    assert "What would feel most helpful" in mock_reply(generic)


def test_live_mode_requires_key(monkeypatch):
    monkeypatch.setenv("MOCK_MODE", "false")
    monkeypatch.delenv("GROQ_API_KEY", raising=False)
    response = client.post(
        "/api/chat",
        json={
            "messages": [{"role": "user", "content": "Hello"}],
            "tone": "professional",
        },
    )
    assert response.status_code == 503


@pytest.mark.parametrize(
    "tone",
    ["professional", "casual", "sarcastic", "technical", "eli5", "sad", "custom"],
)
def test_live_mode_uses_tone_prompt(monkeypatch, tone):
    import app.llm as llm

    captured = {}

    class FakeModel:
        async def astream(self, messages):
            captured["messages"] = messages
            yield SimpleNamespace(content="Live response")

    def initialize(temperature):
        captured["temperature"] = temperature
        return FakeModel()

    monkeypatch.setenv("MOCK_MODE", "false")
    monkeypatch.setenv("GROQ_API_KEY", "test-placeholder")
    monkeypatch.setattr(llm, "init_chat_model", initialize)
    request = ChatRequest(
        messages=[{"role": "user", "content": "Hello"}],
        tone=tone,
        custom_instruction="Use poetry",
        temperature=0.5,
    )
    response = client.post("/api/chat", json=request.model_dump())
    assert response.status_code == 200
    assert "Live response" in response.text
    assert "[DONE]" in response.text
    assert captured["temperature"] == 0.5
    assert captured["messages"][0].content == build_system_prompt(request)


def test_model_error_is_reported_without_provider_details(monkeypatch):
    import app.main as main
    import httpx
    from groq import AuthenticationError

    async def failing_stream(request):
        raise AuthenticationError(
            "private provider details",
            response=httpx.Response(
                401, request=httpx.Request("POST", "https://api.groq.com")
            ),
            body=None,
        )
        yield ""

    monkeypatch.setenv("MOCK_MODE", "true")
    monkeypatch.setattr(main, "stream_reply", failing_stream)
    response = client.post(
        "/api/chat", json={"messages": [{"role": "user", "content": "Hello"}]}
    )
    assert "rejected the API key" in response.text
    assert "private provider details" not in response.text


@pytest.mark.parametrize(
    ("tone", "preference"),
    [
        ("professional", "professional treatment"),
        ("casual", "relaxed, friendly"),
        ("sarcastic", "without mocking"),
        ("technical", "technical explanations"),
        ("eli5", "easy-to-understand"),
        ("sad", "calm warmth and empathy"),
        ("custom", "User preference: Use poetry"),
    ],
)
def test_preferences_describe_how_to_treat_the_user(tone, preference):
    request = ChatRequest(
        messages=[{"role": "user", "content": "Help me understand this"}],
        tone=tone,
        custom_instruction="Use poetry",
    )
    prompt = build_system_prompt(request)
    assert preference in prompt
    assert "Answer the user's actual question" in prompt
