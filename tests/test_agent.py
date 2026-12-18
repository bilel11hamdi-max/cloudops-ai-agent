
from unittest.mock import patch, Mock

from app.agent.agent import run_agent, execute_tool


@patch("app.agent.agent.requests.post")
def test_agent_returns_ai_response(mock_post):
    mock_post.return_value = Mock(
        status_code=200,
        json=lambda: {
            "message": {
                "content": "Your Docker containers are running."
            }
        }
    )

    mock_post.return_value.raise_for_status = Mock()

    answer = run_agent("Explain my Docker containers")

    assert answer == "Your Docker containers are running."
    mock_post.assert_called_once()


@patch("app.agent.agent.list_containers")
def test_execute_list_containers(mock_list):
    mock_list.return_value = [
        {"Names": "test-container", "Status": "Up"}
    ]

    result = execute_tool("list_containers", {})

    assert result[0]["Names"] == "test-container"
    mock_list.assert_called_once()


def test_execute_unknown_tool():
    try:
        execute_tool("unknown_tool", {})
        assert False, "Expected ValueError"
    except ValueError as error:
        assert "Unknown tool" in str(error)

