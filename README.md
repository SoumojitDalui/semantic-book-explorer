# Scalable Book Retrieval

I built this project around semantic retrieval over a large book corpus. It starts with flat nearest-neighbor search and then moves toward graph-based and approximate indexing methods that scale better than brute-force lookup.

## ML Focus

- sentence embeddings for semantic retrieval
- k-NN graph construction
- HNSW-style hierarchical search
- approximate nearest neighbor indexing with FAISS
- visualization of embedding structure and neighborhoods

## Included

- Streamlit app: `app.py`
- app dependencies: `requirements.txt`
- cleaned notebook: `notebooks/scalable_retrieval_project_gutenberg.ipynb`
- compact book catalog for the demo app in `data/`
- representative retrieval visualizations in `assets/`

## Excluded

Large embedding dumps and batch artifacts are excluded so the repository stays lightweight and publishable.

## Run The App

```bash
pip install -r requirements.txt
streamlit run app.py
```

## Recruiter Angle

This pairs well with the RAG project because it shows graph-based retrieval and approximate indexing from a more classical search perspective.
