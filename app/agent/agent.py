import requests
import json

from app.tools.docker_tools import (
    list_containers,
    get_container_logs,
    inspect_container
)
OLLAMA_URL = "http://127.0.0.1:11434/api/chat"
MODEL = "qwen2.5:1.5b"
DOCKER_TOOLS = [
    {
        "type": "function",
        "function": {
            "name": "list_containers",
            "description": "List all Docker containers, including running and stopped containers.",
            "parameters": {
                "type": "object",
                "properties": {},
                "required": []
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "get_container_logs",
            "description": "Retrieve the latest logs from a Docker container.",
            "parameters": {
                "type": "object",
                "properties": {
                    "container_name": {
                        "type": "string",
                        "description": "The exact name of the Docker container."
                    },
                    "tail": {
                        "type": "integer",
                        "description": "Number of recent log lines to retrieve. Default is 50."
                    }
                },
                "required": ["container_name"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "inspect_container",
            "description": "Inspect a Docker container to retrieve its status, image, networks and mounts.",
            "parameters": {
                "type": "object",
                "properties": {
                    "container_name": {
                        "type": "string",
                        "description": "The exact name of the Docker container."
                    }
                },
                "required": ["container_name"]
            }
        }
    }
]

def execute_tool(tool_name: str, arguments: dict):
    """
    Execute an approved Docker tool.
    Only predefined read-only tools are allowed.
    """

    if tool_name == "list_containers":
        return list_containers()

    elif tool_name == "get_container_logs":
        return get_container_logs(
            container_name=arguments["container_name"],
            tail=arguments.get("tail", 50)
        )

    elif tool_name == "inspect_container":
        return inspect_container(
            container_name=arguments["container_name"]
        )

    else:
        raise ValueError(f"Unknown tool: {tool_name}")
def run_agent(message: str) -> str:
    """
    Run the CloudOps AI Agent.
    The AI can request approved Docker tools.
    """

    messages = [
        {
            "role": "system",
            "content": (
                "You are CloudOps AI Agent, a Docker troubleshooting assistant. "
                "You can use the available Docker tools to inspect containers, "
                "read logs and list containers. "
                "Use tools when the user asks for real Docker information. "
                "Never invent Docker results. "
                "Never suggest that you executed an action unless it was actually done. "
                "All Docker operations are read-only. "
                "Explain technical problems clearly and propose safe solutions."
            )
        },
        {
            "role": "user",
            "content": message
        }
    ]

    for _ in range(5):

        response = requests.post(
            OLLAMA_URL,
            json={
                "model": MODEL,
                "messages": messages,
                "tools": DOCKER_TOOLS,
                "stream": False
            },
            timeout=120
        )

        response.raise_for_status()

        assistant_message = response.json()["message"]

        messages.append(assistant_message)

        tool_calls = assistant_message.get("tool_calls", [])

        if not tool_calls:
            return assistant_message.get("content", "")

        for tool_call in tool_calls:

            function = tool_call["function"]

            tool_name = function["name"]
            arguments = function.get("arguments", {})

            try:
                result = execute_tool(tool_name, arguments)

                tool_result = {
                    "success": True,
                    "data": result
                }

            except Exception as error:
                tool_result = {
                    "success": False,
                    "error": str(error)
                }

            messages.append({
                "role": "tool",
                "tool_name": tool_name,
                "content": json.dumps(tool_result)
            })

    return "The agent reached its maximum number of tool calls."
