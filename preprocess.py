"""Étape 2 : nettoyage du texte extrait."""
import re
import unicodedata
from collections import Counter

def clean_text(text):
    text = unicodedata.normalize("NFKC", text)          # ligatures, espaces insécables
    text = re.sub(r"[\ue000-\uf8ff●⦁´➔]", "- ", text)   # puces et symboles parasites
    text = re.sub(r"(\w)-\n(\w)", r"\1\2", text)        # mots coupés en fin de ligne
    text = re.sub(r"[ \t]+", " ", text)
    return re.sub(r"\n\s*\n+", "\n\n", text).strip()

def _key(line):
    return re.sub(r"\d+", "#", line.strip().lower())

def _edges(lines):
    return set(range(min(3, len(lines)))) | set(range(max(0, len(lines) - 3), len(lines)))

def preprocess_pages(pages):
    """Retire les en-têtes et pieds de page répétés, puis nettoie."""
    counts, totals = Counter(), Counter()
    for p in pages:
        lines = [l for l in p["text"].splitlines() if l.strip()]
        totals[p["doc"]] += 1
        counts.update({(p["doc"], _key(lines[i])) for i in _edges(lines)})
    result = []
    for p in pages:
        lines = [l for l in p["text"].splitlines() if l.strip()]
        edges, n = _edges(lines), totals[p["doc"]]
        kept = [l for i, l in enumerate(lines)
                if not (i in edges and n >= 3 and counts[(p["doc"], _key(l))] > 0.6 * n)]
        text = clean_text("\n".join(kept))
        if text:
            result.append({**p, "text": text})
    return result
