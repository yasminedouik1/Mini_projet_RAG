# AntibioGuide : assistant RAG sur le bon usage des antibiotiques

Outil pédagogique, ne remplace pas un avis médical.

## Installation (Windows)
    python -m venv .venv
    .venv\Scripts\activate
    pip install -r requirements.txt
    ollama pull nomic-embed-text
    ollama pull llama3.1:8b

## Lancement
1. Placer les PDF dans `data/`.
2. `streamlit run app.py`
3. Cliquer sur « Indexer le corpus », puis poser une question.

## Corpus (Haute Autorité de Santé)
- Synthèse : https://has-sante.fr/upload/docs/application/pdf/2024-08/choix_et_durees_dantibiotherapie_synthese_actualisation_aout_2024__mel_v2.pdf
- Fiche cystite : https://www.has-sante.fr/upload/docs/application/pdf/2021-08/fiche_memo_cystite_durees_antibiotherapies_.pdf
- Fiche angine adulte : https://www.has-sante.fr/jcms/c_2724047/fr/fiche-memo-angine-aigue-de-l-adulte
- Fiche angine enfant : https://www.has-sante.fr/jcms/c_2724051/fr/choix-et-duree-de-l-antibiotherapie-angine-aigue-de-l-enfant-fiche-memo
- Rapport d'élaboration (extrait) : https://www.has-sante.fr/upload/docs/application/pdf/2021-08/rapport_elaboration__durees_antibiotherapies_coi_2021_07_15_v2.pdf

## Traçabilité
| Étape | Fichier | Fonction |
|---|---|---|
| 1. Loading | loader.py | load_documents |
| 2. Parsing et prétraitement | loader.py, preprocess.py | load_documents, preprocess_pages, clean_text |
| 3. Chunking et métadonnées | chunker.py | chunk_pages |
| 4. Embeddings | embedder.py | embed_documents, embed_query |
| 5. Indexation et stockage | indexer.py | build_index, get_collection |
| 6. Retrieval | retriever.py | retrieve |
| 7. Augmentation | generator.py | build_prompt |
| 8. Génération | generator.py | generate_answer |
