"""Paramètres du projet"""
DATA_DIR = "data"
DB_DIR = "chroma_db"
COLLECTION = "antibioguide"
EMBED_MODEL = "nomic-embed-text"
LLM_MODEL = "llama3.1:8b"   
CHUNK_SIZE = 900            
CHUNK_OVERLAP = 150
TOP_K = 5
MIN_SCORE = 0.35            # similarité cosinus minimale, à calibrer
REFUS = "Information insuffisante dans le corpus pour répondre à cette question."
