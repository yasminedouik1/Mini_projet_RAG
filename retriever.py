"""Étape 6 : recherche des Top-k chunks."""
from config import TOP_K
from embedder import embed_query
from indexer import get_collection

def retrieve(question, k=TOP_K):
    res = get_collection().query(query_embeddings=[embed_query(question)], n_results=k)
    return [{"id": i, "text": t, "doc": m["doc"], "page": m["page"], "score": 1 - d}
            for i, t, m, d in zip(res["ids"][0], res["documents"][0],
                                  res["metadatas"][0], res["distances"][0])]
