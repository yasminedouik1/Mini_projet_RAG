"""Interface Streamlit : questions, sources, historique et diagnostic."""
import streamlit as st
from config import DATA_DIR, REFUS
from loader import load_documents
from preprocess import preprocess_pages
from chunker import chunk_pages
from indexer import build_index, get_collection
from retriever import retrieve
from generator import generate_answer

st.set_page_config(page_title="AntibioGuide", page_icon="💊")
st.title("AntibioGuide")
st.warning("Outil pédagogique, ne remplace pas un avis médical.")

with st.sidebar:
    if st.button("Indexer le corpus"):
        with st.spinner("Indexation en cours..."):
            try:
                st.success(build_index())
            except Exception as e:
                st.error(f"Indexation impossible : {e}")
    st.metric("Vecteurs indexés", get_collection().count())

chat, diag = st.tabs(["Questions", "Diagnostic"])
history = st.session_state.setdefault("history", [])

with chat:
    with st.form("q", clear_on_submit=True):
        question = st.text_input("Votre question")
        sent = st.form_submit_button("Poser la question")
    if sent and question.strip():
        if get_collection().count() == 0:
            st.error("Indexez d'abord le corpus (menu de gauche).")
        else:
            with st.spinner("Recherche et génération..."):
                chunks = retrieve(question)
                history.append((question, generate_answer(question, chunks), chunks))
    for q, answer, chunks in reversed(history):
        with st.chat_message("user"):
            st.write(q)
        with st.chat_message("assistant"):
            st.write(answer)
            if REFUS not in answer:
                st.caption("Extraits fournis au modèle :")
                for n, c in enumerate(chunks, start=1):
                    st.caption(f"[{n}] {c['doc']}, page {c['page']}")
            with st.expander("Chunks récupérés"):
                for c in chunks:
                    st.markdown(f"**{c['doc']}, page {c['page']}** (score {c['score']:.3f})")
                    st.text(c["text"])

with diag:
    if st.checkbox("Afficher le chargement, le texte et les chunks"):
        raw = load_documents(DATA_DIR)
        pages = preprocess_pages(raw)
        chunks = chunk_pages(pages)
        docs = sorted({p["doc"] for p in raw})
        st.table([{"document": d, "pages": sum(p["doc"] == d for p in raw)} for d in docs])
        st.write(f"Nombre total de chunks : {len(chunks)}")
        if pages:
            st.subheader("Texte après prétraitement")
            st.text(pages[0]["text"][:1500])
            st.subheader("Exemples de chunks")
            st.json(chunks[:2])
