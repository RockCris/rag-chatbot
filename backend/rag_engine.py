from config import LLM_MODE, OPENAI_API_KEY
from vector_store import search_documents

MOCK_RESPONSES = {
    "hola": "¡Hola! Soy tu asistente virtual. Pregúntame sobre los documentos que hayas subido.",
    "hello": "Hello! I'm your virtual assistant. Ask me anything about your uploaded documents.",
    "gracias": "¡De nada! Si tienes más preguntas, aquí estoy.",
    "thanks": "You're welcome! Let me know if you need anything else.",
}


def query_documents(question: str, collection_name="documents") -> str:
    docs = search_documents(question, collection_name=collection_name)

    if not docs:
        return "No encontré información relevante en los documentos. ¿Podrías reformular la pregunta?"

    context = "\n\n".join([d.page_content for d in docs])

    if LLM_MODE == "openai" and OPENAI_API_KEY:
        return _query_openai(question, context)

    return _query_demo(question, context)


def _query_demo(question: str, context: str) -> str:
    q = question.lower().strip()
    for key, response in MOCK_RESPONSES.items():
        if key in q:
            return response

    snippet = context[:300]
    return f"""📄 **Modo demo** — Conectá una API key de OpenAI para respuestas inteligentes.

Basado en los documentos, encontré esta información relevante:

> {snippet}

📌 Preguntaste: *{question}*

Para activar respuestas reales, agregá tu OPENAI_API_KEY en el backend/config o configurá la variable de entorno."""


def _query_openai(question: str, context: str) -> str:
    from langchain_openai import ChatOpenAI
    from langchain.chains import RetrievalQA

    llm = ChatOpenAI(model="gpt-4o-mini", api_key=OPENAI_API_KEY)
    prompt = f"""Usá el siguiente contexto para responder la pregunta.
Si no encontrás la respuesta en el contexto, decí que no tenés esa información.

Contexto:
{context}

Pregunta: {question}

Respuesta:"""

    response = llm.invoke(prompt)
    return response.content
