# RAG Chatbot — PDF Question Answering

Chatbot that lets you upload PDF documents and ask questions about their content. Uses Retrieval-Augmented Generation (RAG) with vector search to find relevant information.

Built with FastAPI, LangChain, Chroma DB, and React.

## Features

- Upload PDF documents via drag-and-drop or file picker
- Ask natural language questions about document content
- Vector search retrieves the most relevant passages
- **Demo mode**: works without an API key (mock responses with context)
- **Live mode**: plug in an OpenAI API key for real AI answers
- Clean, responsive chat UI

## Tech Stack

| Layer | Technology |
|-------|-----------|
| Backend | Python, FastAPI, LangChain |
| Vector Store | Chroma DB |
| Embeddings | sentence-transformers (all-MiniLM-L6-v2) |
| Frontend | React, TypeScript, Vite |
| PDF Parsing | PyPDF, Unstructured |

## Quick Start

### Backend

```bash
cd backend
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
cp .env.example .env

# Edit .env — add your OpenAI key for live mode:
# OPENAI_API_KEY=sk-...

uvicorn main:app --host 0.0.0.0 --port 8000
```

### Frontend

```bash
cd frontend
npm install
npm run dev
```

Open http://localhost:5173 in your browser.

## Usage

1. Upload a PDF using the file picker
2. Wait for processing confirmation
3. Type questions about the document content
4. Get answers extracted from your documents

### Demo vs Live Mode

- **Demo** (default): shows document context with a prompt to add an API key
- **Live**: set `OPENAI_API_KEY` in `.env` and `LLM_MODE=openai` for real AI answers
