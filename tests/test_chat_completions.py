from fastapi.testclient import TestClient

from gateway.app.main import create_app


def test_chat_completions_returns_openai_like_response() -> None:
    client = TestClient(create_app())

    response = client.post(
        "/v1/chat/completions",
        json={
            "model": "mock-llm",
            "messages": [{"role": "user", "content": "Bonjour"}],
        },
    )

    assert response.status_code == 200
    payload = response.json()
    assert payload["object"] == "chat.completion"
    assert payload["model"] == "mock-llm"
    assert payload["choices"][0]["message"]["role"] == "assistant"
    assert payload["backend_id"] == "mock-fast"
    assert payload["routing_policy"] == "least_latency"
    assert payload["routing_attempts"] == ["mock-fast"]


def test_chat_completions_rejects_streaming_until_sse_is_implemented() -> None:
    client = TestClient(create_app())

    response = client.post(
        "/v1/chat/completions",
        json={
            "model": "mock-llm",
            "stream": True,
            "messages": [{"role": "user", "content": "Bonjour"}],
        },
    )

    assert response.status_code == 400