import streamlit as st
from backend.pdf_export import export_chat
from backend.summarizer import summarize_document

from backend.rag_pipeline import (
    process_documents,
    answer_question
)

# --------------------------------------------------
# Page Configuration
# --------------------------------------------------

st.set_page_config(
    page_title="Enterprise RAG Knowledge Assistant",
    page_icon="📚",
    layout="wide"
)

# --------------------------------------------------
# Session State
# --------------------------------------------------

if "documents" not in st.session_state:
    st.session_state.documents = []

if "chunks" not in st.session_state:
    st.session_state.chunks = []

if "vector_db" not in st.session_state:
    st.session_state.vector_db = None

if "retriever" not in st.session_state:
    st.session_state.retriever = None

if "messages" not in st.session_state:
    st.session_state.messages = []

# --------------------------------------------------
# Title
# --------------------------------------------------

st.title("📚 Enterprise RAG Knowledge Assistant")

st.markdown(
    "Upload your documents and ask questions using AI-powered Retrieval-Augmented Generation (RAG)."
)

st.divider()

# --------------------------------------------------
# Top Buttons
# --------------------------------------------------

col1, col2, col3 = st.columns(3)

summarize_btn = col1.button("📝 Summarize")
download_btn = col2.button("📥 Download Chat")
reset_btn = col3.button("🔄 Reset Conversation")

st.divider()

# --------------------------------------------------
# Reset Conversation
# --------------------------------------------------

if reset_btn:

    st.session_state.messages = []

    st.success("Conversation reset successfully.")

    st.rerun()

# --------------------------------------------------
# Summarize
# --------------------------------------------------

if summarize_btn:

    if st.session_state.documents:

        with st.spinner("Generating Summary..."):

            summary = summarize_document(
                st.session_state.documents
            )

        st.subheader("📄 Document Summary")

        st.info(summary)

    else:

        st.warning("Please upload a document first.")

# --------------------------------------------------
# Download Chat
# --------------------------------------------------

if download_btn:

    if st.session_state.messages:

        pdf_file = export_chat(
            st.session_state.messages
        )

        with open(pdf_file, "rb") as file:

            st.download_button(
                label="⬇ Download PDF",
                data=file,
                file_name="Enterprise_RAG_Chat.pdf",
                mime="application/pdf"
            )

    else:

        st.warning("No chat available.")

# --------------------------------------------------
# Sidebar
# --------------------------------------------------

with st.sidebar:

    st.header("📂 Upload Documents")

    uploaded_files = st.file_uploader(
        "Choose PDF, DOCX or TXT files",
        type=["pdf", "docx", "txt"],
        accept_multiple_files=True
    )

    if uploaded_files:

        result = process_documents(uploaded_files)

        st.session_state.documents = result["documents"]
        st.session_state.chunks = result["chunks"]
        st.session_state.vector_db = result["vector_db"]
        st.session_state.retriever = result["retriever"]

        st.success(f"{len(uploaded_files)} document(s) loaded successfully.")

        st.subheader("Uploaded Files")

        for file in uploaded_files:
            st.write(f"✅ {file.name}")

# --------------------------------------------------
# Chat History
# --------------------------------------------------

st.subheader("💬 Chat")

for message in st.session_state.messages:

    with st.chat_message(message["role"]):

        st.write(message["content"])

# --------------------------------------------------
# Chat Input
# --------------------------------------------------

question = st.chat_input("Ask a question about your documents...")

if question:

    retrieved_docs = None

    st.session_state.messages.append(
        {
            "role": "user",
            "content": question
        }
    )

    with st.chat_message("user"):

        st.write(question)

    if st.session_state.retriever is None:

        answer = "⚠️ Please upload a document first."

    else:

        with st.spinner("Searching documents and generating answer..."):

            answer, retrieved_docs = answer_question(
                retriever=st.session_state.retriever,
                question=question,
                chat_history=st.session_state.messages
            )

    st.session_state.messages.append(
        {
            "role": "assistant",
            "content": answer
        }
    )

    with st.chat_message("assistant"):

        st.write(answer)

        if retrieved_docs:

            with st.expander("📚 Sources Used"):

                for i, doc in enumerate(retrieved_docs, 1):

                    source = doc.metadata.get(
                        "source",
                        "Unknown File"
                    )

                    filename = source.split("\\")[-1].split("/")[-1]

                    page = doc.metadata.get(
                        "page",
                        "N/A"
                    )

                    st.markdown(f"### 📄 Source {i}")

                    st.info(
                        f"""
**File:** {filename}

**Page:** {page}
"""
                    )

                    st.code(
                        doc.page_content[:500]
                    )

                    st.divider()

# --------------------------------------------------
# Document Preview
# --------------------------------------------------

if st.session_state.documents:

    st.divider()

    with st.expander("📄 Document Preview"):

        st.write(
            st.session_state.documents[0].page_content[:3000]
        )

# --------------------------------------------------
# Chunk Information
# --------------------------------------------------

if st.session_state.chunks:

    st.divider()

    st.subheader("📑 Document Chunks")

    st.success(
        f"Total Chunks Created : {len(st.session_state.chunks)}"
    )

# --------------------------------------------------
# Vector Store Information
# --------------------------------------------------

if st.session_state.vector_db:

    st.divider()

    st.subheader("🗄️ Vector Store")

    st.success("✅ FAISS Vector Store Created Successfully")

    st.info("Semantic Search is Ready.")