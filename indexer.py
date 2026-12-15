"""Étape 5 : indexation et stockage dans Chroma."""
import chromadb
from config import DATA_DIR, DB_DIR, COLLECTION
from loader import load_documents
from preprocess import preprocess_pages
from chunker import chunk_pages
from embedder import embed_documents

def get_collection():
    client = chromadb.PersistentClient(path=DB_DIR)
    return client.get_or_create_collection(COLLECTION, metadata={"hnsw:space": "cosine"})

def build_index():
    chunks = chunk_pages(preprocess_pages(load_documents(DATA_DIR)))
    if not chunks:
        raise ValueError("Aucun texte trouvé : ajoutez des PDF dans le dossier data/.")
    vectors = embed_documents([c["text"] for c in chunks])
    client = chromadb.PersistentClient(path=DB_DIR)
    get_collection()
    client.delete_collection(COLLECTION)   # réindexation propre
    collection = get_collection()
    collection.add(ids=[c["id"] for c in chunks], embeddings=vectors,
                   documents=[c["text"] for c in chunks],
                   metadatas=[{"doc": c["doc"], "page": c["page"]} for c in chunks])
    return {"vecteurs": collection.count(), "dimension": len(vectors[0])}

if __name__ == "__main__":
    print(build_index())
