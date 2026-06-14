from langchain_community.document_loaders import PyPDFLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter
from config import UPLOAD_DIR
from pathlib import Path


def load_pdf(file_path: str) -> list:
    loader = PyPDFLoader(file_path)
    return loader.load()


def split_documents(docs: list, chunk_size=500, chunk_overlap=100):
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=chunk_size,
        chunk_overlap=chunk_overlap,
        separators=["\n\n", "\n", ".", " ", ""],
    )
    return splitter.split_documents(docs)


def process_uploaded_file(filename: str) -> list:
    file_path = str(UPLOAD_DIR / filename)
    raw_docs = load_pdf(file_path)
    return split_documents(raw_docs)
