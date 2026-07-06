from pypdf import PdfReader
from langchain_text_splitters import RecursiveCharacterTextSplitter

from fastembed import TextEmbedding
import faiss
import numpy as np
import os
from dotenv import load_dotenv
import google.generativeai as genai

load_dotenv()

genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

model = genai.GenerativeModel("gemini-2.5-flash")

embedder = TextEmbedding()


def extract_text_from_pdf(pdf_path):
    reader = PdfReader(pdf_path)

    text = ""

    for page in reader.pages:
        page_text = page.extract_text()

        if page_text:
            text += page_text + "\n"

    return text


def split_text(text):
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=100
    )

    return splitter.split_text(text)


def create_vector_store(chunks):
    embeddings = list(embedder.embed(chunks))
    embeddings = np.array(embeddings).astype("float32")

    index = faiss.IndexFlatL2(embeddings.shape[1])
    index.add(embeddings)

    return index


def retrieve_chunks(question, chunks, index, k=3):
    query_embedding = np.array(
        list(embedder.embed([question]))
    ).astype("float32")

    distances, indices = index.search(query_embedding, k)

    return [chunks[i] for i in indices[0]]

def generate_answer(question, retrieved_chunks):

    context = "\n\n".join(retrieved_chunks)

    prompt = f"""
You are a helpful AI assistant.

Answer ONLY using the context below.

If the answer is not found in the context, say:
'I could not find that information in the uploaded document.'

Context:
{context}

Question:
{question}
"""

    response = model.generate_content(prompt)

    return response.text