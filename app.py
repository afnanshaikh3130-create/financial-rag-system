# AI-Powered Financial Document Management System using RAG

## Overview
This project is an AI-powered Financial Document Management System built using FastAPI and Retrieval-Augmented Generation (RAG) architecture.

The system allows users to:
- Register and Login using JWT Authentication
- Upload Financial PDF Documents
- Extract Text from PDFs
- Split Documents into Semantic Chunks
- Generate Embeddings using Sentence Transformers
- Store Embeddings in FAISS Vector Database
- Perform Semantic Search on Financial Documents

---

## Features
- JWT Authentication
- PDF Upload API
- PDF Text Extraction
- LangChain Text Chunking
- Sentence Transformer Embeddings
- FAISS Vector Search
- Semantic Financial Query Search
- REST APIs using FastAPI

---

## Technologies Used
- Python
- FastAPI
- LangChain
- Sentence Transformers
- FAISS
- SQLite
- SQLAlchemy
- JWT Authentication
- PyPDF

---

## Project Architecture

User Query → Embedding Model → FAISS Vector Search → Relevant Financial Chunks Retrieved

---

## Installation

### Clone Repository

```bash
git clone <your-github-repo-link>
```

### Create Virtual Environment

```bash
python -m venv venv
```

### Activate Virtual Environment

```bash
venv\Scripts\activate
```

### Install Requirements

```bash
pip install -r requirements.txt
```

### Run FastAPI Server

```bash
python -m uvicorn app:app --reload
```

---

## API Endpoints

| Endpoint | Method | Description |
|---|---|---|
| /register | POST | User Registration |
| /login | POST | User Login |
| /upload | POST | Upload PDF Document |
| /search | GET | Semantic Search |

---

## Example Semantic Query

```text
financial risk related to debt
```

---

## Future Enhancements
- Multi-document support
- OpenAI LLM Integration
- Chatbot Interface
- Cloud Deployment
- Role-Based Access Control
- Hybrid Search

---

## Author
Afnan Shaikh