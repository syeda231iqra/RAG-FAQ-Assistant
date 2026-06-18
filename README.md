# Simple RAG FAQ Assistant

A beginner-friendly RAG-style project for AI and Voice AI interviews.

## What this project shows
This project demonstrates the basic idea of **RAG: Retrieval-Augmented Generation**.

Instead of answering directly, the system first searches a small knowledge base and retrieves relevant information.

## Flow

**User Question → Vector Search → Relevant Documents → Final Answer**

## Features
- FastAPI backend
- Simple vector search using cosine similarity
- Small knowledge base about Voice AI concepts
- Easy to replace mock vector logic with real embeddings later

## Run Locally

```bash
pip install -r requirements.txt
uvicorn main:app --reload
```

Open:

```text
http://127.0.0.1:8000/docs
```

## Example Request

Endpoint:

```text
POST /ask
```

Body:

```json
{
  "question": "How can latency be reduced in voice AI?"
}
```

## Interview Explanation
I built this project to demonstrate my understanding of RAG. The system converts the question and documents into simple vector representations, calculates similarity, retrieves the most relevant documents, and then creates an answer using that context. In production, I would replace the simple word-count vectors with real embeddings and use a vector database such as FAISS, ChromaDB, Pinecone, or Qdrant.
