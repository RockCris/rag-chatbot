import os
import shutil
import uuid
from pathlib import Path

from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

from config import UPLOAD_DIR
from pdf_loader import process_uploaded_file
from vector_store import create_vectorstore
from rag_engine import query_documents

app = FastAPI(title="RAG Chatbot API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class QueryRequest(BaseModel):
    question: str


class QueryResponse(BaseModel):
    answer: str


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/upload")
async def upload_pdf(file: UploadFile = File(...)):
    if not file.filename.endswith(".pdf"):
        raise HTTPException(400, "Solo archivos PDF")

    filename = f"{uuid.uuid4()}_{file.filename}"
    file_path = UPLOAD_DIR / filename

    with open(file_path, "wb") as f:
        content = await file.read()
        f.write(content)

    try:
        chunks = process_uploaded_file(filename)
        create_vectorstore(chunks)
        return {"message": f"Procesado: {len(chunks)} fragmentos", "chunks": len(chunks)}
    except Exception as e:
        os.remove(file_path)
        raise HTTPException(500, f"Error procesando PDF: {str(e)}")


@app.post("/query", response_model=QueryResponse)
def query(req: QueryRequest):
    if not req.question.strip():
        raise HTTPException(400, "La pregunta no puede estar vacía")
    answer = query_documents(req.question)
    return QueryResponse(answer=answer)


@app.post("/reset")
def reset():
    shutil.rmtree(UPLOAD_DIR, ignore_errors=True)
    shutil.rmtree("/Users/cristianmartinez/Projects/rag-chatbot/backend/chroma_db", ignore_errors=True)
    UPLOAD_DIR.mkdir(exist_ok=True)
    return {"message": "Documentos y base de conocimiento eliminados"}
