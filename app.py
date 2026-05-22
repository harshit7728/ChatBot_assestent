import streamlit as st
import uuid

from oss_assistant import oss_Model
from frontier_assistant import normal_Model


# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="AI Chatbot",
    page_icon="🤖",
    layout="centered"
)

# ---------------- THREAD ID ----------------
if "thread_id" not in st.session_state:
    st.session_state.thread_id = str(uuid.uuid4())

# ---------------- CHAT HISTORY ----------------
if "messages" not in st.session_state:
    st.session_state.messages = []

# ---------------- TOP BAR ----------------
left, right = st.columns([6, 2])

with left:
    model_type = st.selectbox(
        "SELECT MODEL TYPE",
        ["OSS", "NORMAL"]
    )

with right:
    if st.button("New Chat"):
        st.session_state.thread_id = str(uuid.uuid4())
        st.session_state.messages = []
        st.rerun()

# ---------------- TITLE ----------------
st.title("🤖 AI Chatbot")

# ---------------- SHOW THREAD ID ----------------
st.caption(f"Thread ID: {st.session_state.thread_id}")

# ---------------- DISPLAY OLD MESSAGES ----------------
for message in st.session_state.messages:

    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# ---------------- USER INPUT ----------------
prompt = st.chat_input("Ask me anything...")

if prompt:

    # Store user message
    st.session_state.messages.append(
        {
            "role": "user",
            "content": prompt
        }
    )

    # Display user message
    with st.chat_message("user"):
        st.markdown(prompt)

    # ---------------- AI RESPONSE ----------------
    if model_type == "OSS":

        response = oss_Model(
            thread_id=st.session_state.thread_id,
            prompt=prompt
        )

    elif model_type == "NORMAL":

        response = normal_Model(
            thread_id=st.session_state.thread_id,
            prompt=prompt
        )

    else:
        response = "Please select model type"

    # ---------------- DISPLAY AI MESSAGE ----------------
    with st.chat_message("assistant"):
        st.markdown(response)

    # Store assistant message
    st.session_state.messages.append(
        {
            "role": "assistant",
            "content": response
        }
    )