from fastapi import FastAPI
from pydantic import BaseModel
import json
from vector_store import search_documents

app = FastAPI(title="Simple RAG FAQ Assistant")


class QuestionRequest(BaseModel):
    question: str


with open("knowledge_base.json", "r", encoding="utf-8") as file:
    DOCUMENTS = json.load(file)


@app.get("/")
def home():
    return {
        "status": "running",
        "project": "Simple RAG FAQ Assistant",
        "description": "Retrieves relevant documents before answering."
    }


@app.post("/ask")
def ask(request: QuestionRequest):
    results = search_documents(request.question, DOCUMENTS, top_k=2)

    context = " ".join([item["document"]["text"] for item in results])

    # Mock LLM response using retrieved context.
    # In production, send question + context to an LLM.
    answer = (
        "Based on the retrieved knowledge base: "
        + context
    )

    return {
        "question": request.question,
        "retrieved_documents": results,
        "answer": answer
    }
