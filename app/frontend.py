
import streamlit as st
import requests

API_URL = "http://127.0.0.1:8000"
CHAT_URL = f"{API_URL}/chat"
HEALTH_URL = f"{API_URL}/health"

st.set_page_config(
    page_title="CloudOps AI Agent",
    page_icon="☁️",
    layout="wide"
)

# ---------------- SIDEBAR ----------------

with st.sidebar:
    st.title("☁️ CloudOps AI")
    st.caption("Docker Troubleshooting Assistant")

    st.divider()

    st.subheader("System Status")

    try:
        health = requests.get(HEALTH_URL, timeout=3)
        if health.status_code == 200:
            st.success("FastAPI: Connected")
        else:
            st.error("FastAPI: Error")
    except requests.RequestException:
        st.error("FastAPI: Disconnected")

    st.info("AI Model: Qwen 2.5 1.5B")
    st.info("Runtime: Ollama")

    st.divider()

    st.subheader("Capabilities")
    st.markdown(
        """
        - Docker container listing
        - Container inspection
        - Log analysis
        - AI-powered troubleshooting
        """
    )

    st.divider()

    if st.button("Clear conversation", use_container_width=True):
        st.session_state.messages = []
        st.rerun()

    st.caption("CloudOps AI Agent | 2026")


# ---------------- MAIN PAGE ----------------

st.title("☁️ CloudOps AI Agent")
st.caption("Intelligent Docker Troubleshooting Assistant")

st.markdown(
    "Monitor, inspect and troubleshoot your Docker environment "
    "using a local AI assistant."
)

st.divider()

# Initialize conversation history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display conversation history
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Chat input
if prompt := st.chat_input("Ask about your Docker containers, logs or configuration..."):

    st.session_state.messages.append({
        "role": "user",
        "content": prompt
    })

    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        with st.spinner("Analyzing Docker environment..."):
            try:
                response = requests.post(
                    CHAT_URL,
                    json={"message": prompt},
                    timeout=180
                )

                response.raise_for_status()
                answer = response.json()["answer"]

            except requests.RequestException as error:
                answer = f"Unable to reach the AI Agent: {error}"

            st.markdown(answer)

    st.session_state.messages.append({
        "role": "assistant",
        "content": answer
    })

