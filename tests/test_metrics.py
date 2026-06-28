from fastapi.testclient import TestClient

from gateway.app.main import create_app


def test_metrics_endpoint_exposes_prometheus_metrics() -> None:
    client = TestClient(create_app())

    response = client.get("/metrics")

    assert response.status_code == 200
    assert "llm_request_total" in response.text
    assert "llm_backend_selected_total" in response.text