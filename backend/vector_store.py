from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import Chroma
from config import CHROMA_DIR


embedding_model = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)


def create_vectorstore(docs: list, collection_name="documents"):
    return Chroma.from_documents(
        documents=docs,
        embedding=embedding_model,
        persist_directory=str(CHROMA_DIR),
        collection_name=collection_name,
    )


def load_vectorstore(collection_name="documents"):
    return Chroma(
        embedding_function=embedding_model,
        persist_directory=str(CHROMA_DIR),
        collection_name=collection_name,
    )


def search_documents(query: str, k: int = 4, collection_name="documents"):
    db = load_vectorstore(collection_name)
    return db.similarity_search(query, k=k)
