from pathlib import Path
import os
import urllib.request
import json

import streamlit as st
from dotenv import load_dotenv

import sys

PROJECT_ROOT = Path(__file__).resolve().parent.parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from app.core.rag_engine import RAGEngine
from app.core.document_processor import process_document
from app.core.ingestion import ingest_directory


load_dotenv()

# Read credentials from Streamlit Cloud secrets when available.
for secret_name in (
    "LLM_PROVIDER",
    "GEMINI_API_KEY",
    "GEMINI_MODEL",
    "QWEN_API_URL",
    "QWEN_HEALTH_URL",
):
    try:
        if secret_name in st.secrets and not os.getenv(secret_name):
            os.environ[secret_name] = str(st.secrets[secret_name])
    except Exception:
        pass

LLM_PROVIDER = os.getenv("LLM_PROVIDER", "gemini").strip().lower()

PROJECT_ROOT = Path(__file__).resolve().parents[1]
DOCUMENTS_PATH = PROJECT_ROOT / "data" / "documents"
QWEN_HEALTH_URL = os.getenv(
    "QWEN_HEALTH_URL",
    "http://127.0.0.1:8001/health"
)

DOCUMENTS_PATH.mkdir(parents=True, exist_ok=True)


st.set_page_config(
    page_title="Pulse Aura AI Assistant",
    page_icon="??",
    layout="wide"
)


@st.cache_resource
def get_engine():
    rag_engine = RAGEngine()
    if rag_engine.vector_store.collection.count() == 0:
        ingest_directory(rag_engine.vector_store)
    return rag_engine


engine = get_engine()


def check_qwen():
    try:
        with urllib.request.urlopen(
            QWEN_HEALTH_URL,
            timeout=3
        ) as response:
            return json.loads(response.read().decode("utf-8"))
    except Exception:
        return None


# SIDEBAR

st.sidebar.title("Pulse Aura")
st.sidebar.caption("AI Business Assistant")
st.sidebar.subheader("System Status")

if LLM_PROVIDER == "gemini":
    if os.getenv("GEMINI_API_KEY", "").strip():
        st.sidebar.success("Gemini selected â€” API key configured")
        st.sidebar.caption("API connectivity is checked when you send a question.")
    else:
        st.sidebar.error("Gemini selected â€” API key is missing.")

elif LLM_PROVIDER == "qwen":
    health = check_qwen()
    if health:
        st.sidebar.success(
            f"Qwen is online: {health.get('model', 'Unknown model')}"
        )
    else:
        st.sidebar.error("Qwen server is offline.")

else:
    st.sidebar.error(f"Unsupported LLM provider: {LLM_PROVIDER}")

st.sidebar.metric(
    "Knowledge Base Chunks",
    engine.vector_store.collection.count()
)

st.sidebar.divider()
st.sidebar.subheader("Admin Panel")

uploaded_file = st.sidebar.file_uploader(
    "Upload business document",
    type=["pdf", "docx", "txt"],
    help="Upload PDF, DOCX or TXT business information."
)

if uploaded_file is not None:
    if st.sidebar.button(
        "Upload and index document",
        use_container_width=True
    ):
        safe_name = Path(uploaded_file.name).name
        destination = DOCUMENTS_PATH / safe_name

        try:
            destination.write_bytes(uploaded_file.getvalue())
            chunks = process_document(destination)

            if not chunks:
                st.sidebar.warning(
                    "No readable text was found in this document."
                )
            else:
                count = engine.vector_store.add_chunks(chunks)

                st.sidebar.success(
                    f"Indexed {count} chunks from {safe_name}"
                )
                st.rerun()

        except Exception as error:
            st.sidebar.error(
                f"Document processing failed: {error}"
            )


if st.sidebar.button(
    "Clear Conversation",
    use_container_width=True
):
    st.session_state.messages = []
    st.rerun()


# MAIN CHAT INTERFACE

st.title("Pulse Aura AI Business Assistant")

st.write(
    "Ask questions about Pulse Aura's products and business "
    "information. The assistant uses uploaded business documents "
    "to find answers."
)

if "messages" not in st.session_state:
    st.session_state.messages = []


# Display previous conversation.
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

        if message.get("sources"):
            with st.expander("View information sources"):
                for source in message["sources"]:
                    st.write(f"- {source}")


# Accept a new question.
question = st.chat_input(
    "Ask Pulse Aura a question..."
)

if question:
    previous_history = st.session_state.messages.copy()

    st.session_state.messages.append({
        "role": "user",
        "content": question
    })

    with st.chat_message("user"):
        st.markdown(question)

    with st.chat_message("assistant"):
        with st.spinner("Searching business knowledge..."):
            try:
                result = engine.ask(
                    question,
                    history=previous_history
                )

                answer = result["answer"]
                sources = result["sources"]

                st.markdown(answer)

                if sources:
                    with st.expander("View information sources"):
                        for source in sources:
                            st.write(f"- {source}")

                st.session_state.messages.append({
                    "role": "assistant",
                    "content": answer,
                    "sources": sources
                })

            except Exception as error:
                answer = (
                    "I encountered a problem while processing "
                    "your question. Please try again."
                )

                st.error(answer)
                st.caption(str(error))

                st.session_state.messages.append({
                    "role": "assistant",
                    "content": answer,
                    "sources": []
                })
