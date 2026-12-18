import requests

OLLAMA_URL = "http://127.0.0.1:11434/api/chat"
MODEL = "qwen2.5:1.5b"


def ask_ai(message: str) -> str:
    payload = {
        "model": MODEL,
        "messages": [
            {
                "role": "system",
                "content": (
                    "You are CloudOps AI Agent, an assistant specialized "
                    "in Docker, Linux, networking and DevOps troubleshooting. "
                    "Give clear and practical technical answers."
                )
            },
            {
                "role": "user",
                "content": message
            }
        ],
        "stream": False
    }

    try:
        response = requests.post(
            OLLAMA_URL,
            json=payload,
            timeout=120
        )
        response.raise_for_status()

        result = response.json()
        return result["message"]["content"]

    except requests.RequestException as error:
        raise RuntimeError(f"Unable to communicate with Ollama: {error}")
