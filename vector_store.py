import math
import re
from collections import Counter


def tokenize(text: str):
    return re.findall(r"[a-zA-Z0-9]+", text.lower())


def text_to_vector(text: str):
    """
    Simple embedding-like vector using word counts.
    In production, this can be replaced with OpenAI embeddings,
    sentence-transformers, or any embedding model.
    """
    return Counter(tokenize(text))


def cosine_similarity(vec1, vec2):
    common_words = set(vec1.keys()) & set(vec2.keys())
    dot_product = sum(vec1[word] * vec2[word] for word in common_words)

    norm1 = math.sqrt(sum(value ** 2 for value in vec1.values()))
    norm2 = math.sqrt(sum(value ** 2 for value in vec2.values()))

    if norm1 == 0 or norm2 == 0:
        return 0.0

    return dot_product / (norm1 * norm2)


def search_documents(query: str, documents: list, top_k: int = 2):
    query_vector = text_to_vector(query)

    scored_docs = []
    for doc in documents:
        doc_vector = text_to_vector(doc["text"])
        score = cosine_similarity(query_vector, doc_vector)
        scored_docs.append({
            "score": round(score, 4),
            "document": doc
        })

    scored_docs.sort(key=lambda item: item["score"], reverse=True)
    return scored_docs[:top_k]
