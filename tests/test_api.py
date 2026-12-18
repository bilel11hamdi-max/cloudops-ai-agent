
from fastapi.testclient import TestClient
from unittest.mock import patch

from app.main import app

client = TestClient(app)


def test_home():
    response = client.get("/")

    assert response.status_code == 200
    assert response.json()["status"] == "running"


def test_health():
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json()["status"] == "healthy"


@patch("app.main.run_agent")
def test_chat(mock_agent):
    mock_agent.return_value = "Both Docker containers are running."

    response = client.post(
        "/chat",
        json={"message": "List my containers"}
    )

    assert response.status_code == 200
    assert response.json()["answer"] == "Both Docker containers are running."


def test_chat_empty_message():
    response = client.post(
        "/chat",
        json={"message": "   "}
    )

    assert response.status_code == 400
    assert response.json()["detail"] == "Message cannot be empty"

