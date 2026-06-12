from fastapi.testclient import TestClient

from app.main import app


client = TestClient(app)


def test_health_endpoint():
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_chat_password_reset():
    response = client.post(
        "/chat",
        json={"message": "I forgot my password"}
    )

    data = response.json()

    assert response.status_code == 200
    assert data["intent"] == "password_reset"


def test_chat_wifi_issue():
    response = client.post(
        "/chat",
        json={"message": "My internet is not working"}
    )

    data = response.json()

    assert response.status_code == 200
    assert data["intent"] == "wifi_issue"