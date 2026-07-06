import streamlit as st
import os

from rag import (
    extract_text_from_pdf,
    split_text,
    create_vector_store,
    retrieve_chunks,
    generate_answer
)

with st.sidebar:

    st.header("📌 About")

    st.write("""
This application uses:

- 📄 PDF Upload
- ✂️ Text Chunking
- 🔍 Semantic Search
- 🗂️ FAISS Vector Database
- 🤖 Google Gemini
    """)

    st.divider()

    st.info("Upload a PDF and start asking questions.")

st.set_page_config(
    page_title="RAG Assistant",
    page_icon="📄",
    layout="wide"
)

st.title("📄 RAG Document Assistant")

st.markdown(
"""
Ask questions about your uploaded documents using
**Retrieval-Augmented Generation (RAG)** powered by
**Google Gemini** and **FAISS**.
"""
)

os.makedirs("uploaded_docs", exist_ok=True)

uploaded_file = st.file_uploader(
    "Upload PDF",
    type=["pdf"],
    help="Supported format: PDF"
)

# Variables used later
chunks = None
index = None

if uploaded_file:
    try:
        save_path = os.path.join(
            "uploaded_docs",
            uploaded_file.name
        )

        with open(save_path, "wb") as f:
            f.write(uploaded_file.getbuffer())

        st.success("PDF uploaded!")

        text = extract_text_from_pdf(save_path)

        st.write("Characters:", len(text))

        if not text.strip():
            st.error("No text could be extracted from this PDF.")
            st.stop()

        chunks = split_text(text)

        col1, col2 = st.columns(2)

        with col1:
         st.metric("Characters", len(text))

        with col2:
         st.metric("Chunks", len(chunks))

        index = create_vector_store(chunks)

        st.subheader("First Chunk")

        st.text_area(
            "Preview",
            chunks[0],
            height=250
        )

    except Exception as e:
        st.exception(e)

# -------------------------
# Ask Questions
# -------------------------

if chunks is not None and index is not None:

    question = st.text_input("Ask a Question")

    if question.strip():

        retrieved = retrieve_chunks(
            question,
            chunks,
            index
        )

        with st.spinner("Generating answer..."):

          answer = generate_answer(
        question,
        retrieved
    )

        st.subheader("Answer")
        st.info(answer)

        st.subheader("Retrieved Context")

        for i, chunk in enumerate(retrieved, start=1):
         st.markdown(f"### Chunk {i}")
         st.write(chunk)
         st.divider()
         st.caption(
                "Built using Streamlit • Google Gemini • FAISS • PyPDF"
)