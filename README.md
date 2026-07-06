# 📄 RAG Document Assistant

A Retrieval-Augmented Generation (RAG) application that allows users to upload PDF documents and ask questions about their content. The application retrieves the most relevant information using embeddings and a FAISS vector database, then generates accurate responses using Google Gemini.

---

## 🚀 Features

- 📄 Upload PDF documents
- ✂️ Automatic text extraction
- 🧩 Intelligent text chunking
- 🔍 Semantic document retrieval using embeddings
- 🗂️ FAISS Vector Database for fast similarity search
- 🤖 AI-powered answers using Google Gemini
- 📚 Displays the retrieved context used to generate the answer
- 🎨 Clean and user-friendly Streamlit interface

---

## 🛠️ Tech Stack

| Technology | Purpose |
|------------|---------|
| Python | Programming Language |
| Streamlit | Frontend |
| PyPDF | PDF Text Extraction |
| FAISS | Vector Database |
| FastEmbed | Text Embeddings |
| Google Gemini | Large Language Model |
| LangChain Text Splitter | Document Chunking |

---

## 🧠 RAG Pipeline

```text
                Upload PDF
                     │
                     ▼
            Extract Text
                     │
                     ▼
             Split into Chunks
                     │
                     ▼
          Generate Embeddings
                     │
                     ▼
          Store in FAISS Index
                     │
                     ▼
             User asks Question
                     │
                     ▼
         Semantic Similarity Search
                     │
                     ▼
        Retrieve Top Relevant Chunks
                     │
                     ▼
            Google Gemini 2.5 Flash
                     │
                     ▼
              Final AI Response
```

---

## 📂 Project Structure

```text
RAG-Document-Assistant/
│
├── app.py
├── rag.py
├── requirements.txt
├── README.md
├── .env
├── .gitignore
└── uploaded_docs/
```

---

## ⚙️ Installation

### Clone the repository

```bash
git clone https://github.com/yourusername/RAG-Document-Assistant.git
cd RAG-Document-Assistant
```

### Create Virtual Environment

```bash
python -m venv venv
```

### Activate Environment

**Windows**

```bash
venv\Scripts\activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Create a `.env` file

```text
GEMINI_API_KEY=YOUR_API_KEY
```

### Run the Application

```bash
streamlit run app.py
```

---

## 💻 How to Use

1. Launch the application.
2. Upload a PDF document.
3. Wait for the document to be processed.
4. Ask questions related to the uploaded document.
5. View the AI-generated response.
6. Review the retrieved context used to answer the question.

---
