"""Étape 3 : découpage en chunks avec métadonnées."""
from langchain_text_splitters import RecursiveCharacterTextSplitter
from config import CHUNK_SIZE, CHUNK_OVERLAP

def chunk_pages(pages):
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=CHUNK_SIZE, chunk_overlap=CHUNK_OVERLAP,
        separators=["\n\n", "\n", ". ", " ", ""])
    chunks = []
    for p in pages:
        for i, text in enumerate(splitter.split_text(p["text"])):
            chunks.append({"id": f"{p['doc']}-p{p['page']}-c{i}", "text": text,
                           "doc": p["doc"], "page": p["page"]})
    return chunks
