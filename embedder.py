"""Étape 4 : embeddings avec Ollama."""
import ollama
from config import EMBED_MODEL

def embed_documents(texts):
    # nomic-embed-text attend un préfixe différent pour les documents et les questions
    inputs = [f"search_document: {t}" for t in texts]
    return ollama.embed(model=EMBED_MODEL, input=inputs)["embeddings"]

def embed_query(question):
    return ollama.embed(model=EMBED_MODEL, input=[f"search_query: {question}"])["embeddings"][0]
