import os
import requests
import streamlit as st

# Inside docker compose the backend is reachable by its service name: "backend".
# On your own computer (no Docker) set BACKEND_URL=http://localhost:8000
BACKEND_URL = os.environ.get("BACKEND_URL", "http://backend:8000")

st.set_page_config(page_title="Python Teacher", page_icon="🐍")
st.title("🐍 Python Teacher")
st.caption("Streamlit frontend  →  FastAPI backend  →  Groq")

# Sidebar: is the backend alive?
with st.sidebar:
    st.subheader("Backend")
    st.write(BACKEND_URL)
    try:
        ok = requests.get(f"{BACKEND_URL}/health", timeout=5).json().get("status") == "ok"
    except requests.RequestException:
        ok = False
    st.success("online") if ok else st.error("offline (or waking up)")
    st.caption("Free cloud servers sleep when nobody uses them. The first request can take 30 to 60 seconds.")
    if st.button("Clear chat"):
        st.session_state.messages = []

# Chat history lives in session_state (Streamlit reruns the file on every click)
if "messages" not in st.session_state:
    st.session_state.messages = []

for m in st.session_state.messages:
    with st.chat_message(m["role"]):
        st.write(m["content"])

question = st.chat_input("Ask a Python question...")
if question:
    st.session_state.messages.append({"role": "user", "content": question})
    with st.chat_message("user"):
        st.write(question)

    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            try:
                r = requests.post(f"{BACKEND_URL}/ask", json={"question": question}, timeout=90)
                r.raise_for_status()
                answer = r.json()["answer"]
            except requests.RequestException as e:
                answer = f"Sorry, the backend gave an error: {e}"
        st.write(answer)
    st.session_state.messages.append({"role": "assistant", "content": answer})
