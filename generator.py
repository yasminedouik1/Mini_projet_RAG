"""Étapes 7 et 8 : construction du prompt et génération de la réponse."""
import ollama
from config import LLM_MODEL, MIN_SCORE, REFUS

SYSTEM = f"""Tu es AntibioGuide, un assistant documentaire pédagogique.
Réponds en français, uniquement à partir des extraits fournis.
Ne confonds pas les populations (adulte, enfant, femme enceinte) ni les formes de l'infection.
Cite les extraits utilisés sous la forme [1], [2].
Si les extraits ne contiennent pas la réponse, réponds exactement : {REFUS}"""

def build_prompt(question, chunks):
    context = "\n\n".join(f"[{n}] ({c['doc']}, page {c['page']})\n{c['text']}"
                          for n, c in enumerate(chunks, start=1))
    return f"EXTRAITS :\n{context}\n\nQUESTION : {question}\n\nRÉPONSE :"

def generate_answer(question, chunks):
    if not chunks or chunks[0]["score"] < MIN_SCORE:
        return REFUS
    response = ollama.chat(
        model=LLM_MODEL, options={"temperature": 0, "num_ctx": 4096},
        messages=[{"role": "system", "content": SYSTEM},
                  {"role": "user", "content": build_prompt(question, chunks)}])
    return response["message"]["content"].strip()
