from fastapi.testclient import TestClient

from app.main import analysis_store, app, feedback_store


client = TestClient(app)


def reset_state() -> None:
    feedback_store.clear()
    analysis_store.clear()


def test_health_endpoint_returns_ok() -> None:
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_dashboard_endpoint_returns_expected_sections() -> None:
    response = client.get("/dashboard")

    assert response.status_code == 200
    payload = response.json()
    assert set(payload.keys()) == {"overview", "themes", "priorities", "report"}


def test_missing_analysis_returns_404() -> None:
    reset_state()

    response = client.get("/feedback/999/analysis")

    assert response.status_code == 404
    assert response.json()["detail"] == "Feedback analysis not found"