
[![CloudOps AI Agent CI](https://github.com/bilel11hamdi-max/cloudops-ai-agent/actions/workflows/ci.yml/badge.svg)](https://github.com/bilel11hamdi-max/cloudops-ai-agent/actions/workflows/ci.yml)
# ☁️ CloudOps AI Agent

**An Intelligent Docker Troubleshooting Assistant powered by Local AI.**

CloudOps AI Agent is a Python-based application that uses a local Large Language Model (LLM) to inspect Docker containers, analyze logs, and assist with troubleshooting.

The application combines FastAPI, Streamlit, Docker CLI, and Ollama to provide an interactive AI-powered DevOps assistant.

## Features

- List running and stopped Docker containers.
- Inspect container status, image, networks, and mounts.
- Retrieve and analyze container logs.
- AI-powered Docker troubleshooting.
- Local AI inference using Ollama and Qwen 2.5 1.5B.
- Interactive chat interface built with Streamlit.
- REST API powered by FastAPI.
- Automated tests using Pytest.

## Architecture

```text
User
  |
  v
Streamlit Frontend
  |
  v
FastAPI Backend
  |
  v
AI Agent (Qwen 2.5 via Ollama)
  |
  v
Approved Docker Tools
  |
  v
Docker Environment
```

## Technologies

- Python
- FastAPI
- Streamlit
- Docker
- Ollama
- Qwen 2.5 1.5B
- Pytest
- Git and GitHub

## Prerequisites

- Python 3.11 or newer
- Docker Desktop or Docker Engine
- Ollama

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/cloudops-ai-agent.git
cd cloudops-ai-agent
```

### 2. Create a virtual environment

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements-dev.txt
```

### 4. Install and start Ollama

Download Ollama from:

https://ollama.com/

Pull the AI model:

```bash
ollama pull qwen2.5:1.5b
```

Make sure Ollama is running and accessible at:

```text
http://127.0.0.1:11434
```

### 5. Start the backend

```bash
uvicorn app.main:app --reload
```

FastAPI API:

```text
http://localhost:8000
```

API documentation:

```text
http://localhost:8000/docs
```

### 6. Start the frontend

Open another terminal, activate the virtual environment, and run:

```bash
streamlit run app/frontend.py
```

Frontend:

```text
http://localhost:8501
```

## Running Tests

Run the automated test suite:

```bash
pytest -v
```

The project includes tests for:

- Docker tools
- FastAPI endpoints
- AI Agent logic

## Security

- Docker operations are read-only.
- The agent only executes predefined Docker tools.
- No automatic container restart, deletion, or modification.
- AI inference runs locally through Ollama.
- No external paid AI API is required.

## Project Structure

```text
cloudops-ai-agent/
├── app/
│   ├── agent/
│   │   └── agent.py
│   ├── services/
│   │   └── llm.py
│   ├── tools/
│   │   └── docker_tools.py
│   ├── frontend.py
│   └── main.py
├── tests/
│   ├── test_agent.py
│   ├── test_api.py
│   └── test_docker_tools.py
├── .gitignore
├── requirements.txt
├── requirements-dev.txt
└── README.md
```

## Screenshots

### Application Interface

![CloudOps AI Agent Interface](screenshots/app1.png)

## Author

Developed as a personal Cloud & DevOps engineering project.



