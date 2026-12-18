
import json
import subprocess


def list_containers():
    """
    Retrieve all Docker containers without modifying them.
    """
    try:
        result = subprocess.run(
            ["docker", "ps", "-a", "--format", "{{json .}}"],
            capture_output=True,
            text=True,
            timeout=15,
            check=True
        )

        containers = []

        for line in result.stdout.splitlines():
            if line.strip():
                containers.append(json.loads(line))

        return containers

    except subprocess.TimeoutExpired:
        raise RuntimeError("Docker command timed out")

    except subprocess.CalledProcessError as error:
        raise RuntimeError(error.stderr.strip())

    except json.JSONDecodeError:
        raise RuntimeError("Unable to parse Docker output")


def get_container_logs(container_name: str, tail: int = 50):
    """
    Retrieve the latest logs from a Docker container.
    Read-only operation.
    """
    if not container_name.strip():
        raise ValueError("Container name cannot be empty")

    if not 1 <= tail <= 500:
        raise ValueError("Tail must be between 1 and 500")

    try:
        result = subprocess.run(
            [
                "docker",
                "logs",
                "--tail",
                str(tail),
                container_name
            ],
            capture_output=True,
            text=True,
            timeout=15,
            check=True
        )

        return result.stdout + result.stderr

    except subprocess.TimeoutExpired:
        raise RuntimeError("Docker logs command timed out")

    except subprocess.CalledProcessError as error:
        raise RuntimeError(error.stderr.strip())


def inspect_container(container_name: str):
    """
    Retrieve safe diagnostic information about a Docker container.
    Read-only operation.
    """
    if not container_name.strip():
        raise ValueError("Container name cannot be empty")

    try:
        result = subprocess.run(
            ["docker", "inspect", container_name],
            capture_output=True,
            text=True,
            timeout=15,
            check=True
        )

        data = json.loads(result.stdout)[0]

        state = data.get("State", {})
        config = data.get("Config", {})
        network = data.get("NetworkSettings", {})

        return {
            "name": data.get("Name", "").lstrip("/"),
            "image": config.get("Image"),
            "status": state.get("Status"),
            "running": state.get("Running"),
            "exit_code": state.get("ExitCode"),
            "restart_count": data.get("RestartCount"),
            "error": state.get("Error"),
            "networks": list(network.get("Networks", {}).keys()),
            "mounts": [
                {
                    "type": mount.get("Type"),
                    "source": mount.get("Source"),
                    "destination": mount.get("Destination")
                }
                for mount in data.get("Mounts", [])
            ]
        }

    except subprocess.TimeoutExpired:
        raise RuntimeError("Docker inspect command timed out")

    except subprocess.CalledProcessError as error:
        raise RuntimeError(error.stderr.strip())

    except (json.JSONDecodeError, IndexError):
        raise RuntimeError("Unable to inspect container")

