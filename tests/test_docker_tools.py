
import json
import subprocess
from unittest.mock import patch, Mock

import pytest

from app.tools.docker_tools import (
    list_containers,
    get_container_logs,
    inspect_container
)


@patch("app.tools.docker_tools.subprocess.run")
def test_list_containers(mock_run):
    mock_run.return_value = Mock(
        stdout='{"ID":"123","Names":"test-container"}\n',
        stderr=""
    )

    containers = list_containers()

    assert len(containers) == 1
    assert containers[0]["Names"] == "test-container"


@patch("app.tools.docker_tools.subprocess.run")
def test_get_container_logs(mock_run):
    mock_run.return_value = Mock(
        stdout="Application started successfully",
        stderr=""
    )

    logs = get_container_logs("test-container")

    assert "Application started successfully" in logs
    mock_run.assert_called_once()


@patch("app.tools.docker_tools.subprocess.run")
def test_inspect_container(mock_run):
    mock_data = [{
        "Name": "/test-container",
        "Config": {
            "Image": "nginx:alpine"
        },
        "State": {
            "Status": "running",
            "Running": True,
            "ExitCode": 0,
            "Error": ""
        },
        "RestartCount": 0,
        "NetworkSettings": {
            "Networks": {
                "test-network": {}
            }
        },
        "Mounts": []
    }]

    mock_run.return_value = Mock(
        stdout=json.dumps(mock_data),
        stderr=""
    )

    result = inspect_container("test-container")

    assert result["name"] == "test-container"
    assert result["image"] == "nginx:alpine"
    assert result["running"] is True
    assert result["networks"] == ["test-network"]


def test_get_container_logs_rejects_empty_name():
    with pytest.raises(ValueError):
        get_container_logs("")


def test_get_container_logs_rejects_invalid_tail():
    with pytest.raises(ValueError):
        get_container_logs("test-container", tail=0)

