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
    assert "sadness" in build_system_prompt(request)
    assert "sad" in mock_reply(request)
    response = client.post("/api/chat", json=request.model_dump())
    assert response.status_code == 200
    assert "sad" in response.text
    assert "data: [DONE]" in response.text
    generic = ChatRequest(
        messages=[{"role": "user", "content": "Explain a concept"}], tone="sad"
    )
    assert "disappointing" in mock_reply(generic)
