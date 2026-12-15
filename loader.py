"""Étape 1 : chargement des PDF et extraction du texte page par page."""
from pathlib import Path
import pymupdf

def load_documents(data_dir):
    pages = []
    for path in sorted(Path(data_dir).glob("*.pdf")):
        with pymupdf.open(path) as pdf:
            for number, page in enumerate(pdf, start=1):
                # sort=True suit l'ordre de lecture (utile pour les tableaux)
                pages.append({"doc": path.name, "page": number,
                              "text": page.get_text("text", sort=True)})
    return pages
