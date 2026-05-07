import uuid
import streamlit as st
from langchain_core.messages import AIMessage, HumanMessage, ToolMessage

from langraph_rag_backend import (
    chatbot,
    ingest_pdf,
    retrieve_all_threads,
    thread_document_metadata,
)

# ================= UTIL =================

def generate_thread_id():
    return str(uuid.uuid4())


def reset_chat():
    thread_id = generate_thread_id()
    st.session_state["thread_id"] = thread_id
    add_thread(thread_id)
    st.session_state["message_history"] = []


def add_thread(thread_id):
    if thread_id not in st.session_state["chat_threads"]:
        st.session_state["chat_threads"].append(thread_id)


def load_conversation(thread_id):
    state = chatbot.get_state(
        config={"configurable": {"thread_id": thread_id}}
    )
    return state.values.get("messages", [])


def extract_text(content):
    """Fix: handles dict/list/string outputs safely"""
    if isinstance(content, str):
        return content
    if isinstance(content, dict):
        return content.get("text", str(content))
    if isinstance(content, list):
        return " ".join(str(extract_text(i)) for i in content)
    return str(content)


# ================= INIT =================

if "message_history" not in st.session_state:
    st.session_state["message_history"] = []

if "chat_threads" not in st.session_state:
    st.session_state["chat_threads"] = []

if "ingested_docs" not in st.session_state:
    st.session_state["ingested_docs"] = {}

if "thread_id" not in st.session_state:
    st.session_state["thread_id"] = generate_thread_id()

add_thread(st.session_state["thread_id"])

current_thread = st.session_state["thread_id"]
thread_docs = st.session_state["ingested_docs"].setdefault(current_thread, {})

# ================= SIDEBAR =================

st.sidebar.title("📄 Chat Manager")

if st.sidebar.button("➕ New Chat"):
    reset_chat()
    st.rerun()

uploaded_pdf = st.sidebar.file_uploader("Upload PDF", type=["pdf"])

if uploaded_pdf:
    if uploaded_pdf.name not in thread_docs:
        summary = ingest_pdf(
            uploaded_pdf.getvalue(),
            thread_id=current_thread,
            filename=uploaded_pdf.name,
        )
        thread_docs[uploaded_pdf.name] = summary

# ================= CHAT HISTORY =================

st.title("🤖 Multi Utility Chatbot")

for msg in st.session_state["message_history"]:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# ================= STREAM HANDLER =================

def stream_response(user_input):

    CONFIG = {"configurable": {"thread_id": current_thread}}

    response_stream = chatbot.stream(
        {"messages": [HumanMessage(content=user_input)]},
        config=CONFIG,
        stream_mode="messages",
    )

    for chunk, _ in response_stream:

        # ignore tool messages
        if isinstance(chunk, ToolMessage):
            continue

        # AI message only
        if isinstance(chunk, AIMessage):
            text = extract_text(chunk.content)

            if text and len(text.strip()) > 1:
                yield text


# ================= INPUT =================

user_input = st.chat_input("Ask something...")

if user_input:

    # show user message
    st.session_state["message_history"].append(
        {"role": "user", "content": user_input}
    )

    with st.chat_message("user"):
        st.markdown(user_input)

    # assistant response
    with st.chat_message("assistant"):
        response = st.write_stream(stream_response(user_input))

    # save assistant message
    st.session_state["message_history"].append(
        {"role": "assistant", "content": response}
    )

    # optional metadata
    doc_meta = thread_document_metadata(current_thread)
    if doc_meta:
        st.caption(
            f"📄 {doc_meta.get('filename')} | "
            f"{doc_meta.get('chunks')} chunks | "
            f"{doc_meta.get('documents')} pages"
        )