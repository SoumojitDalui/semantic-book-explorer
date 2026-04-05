# Semantic Book Explorer

Semantic book discovery app for exploring nearest-neighbor retrieval over a curated book catalog, with similarity scoring and an interactive book similarity map.

Live demo: [soumojitdalui-semantic-book-explorer-app-uajqbh.streamlit.app](https://soumojitdalui-semantic-book-explorer-app-uajqbh.streamlit.app/)

## Overview

This project turns semantic book retrieval into a small interactive product. The app lets you search a compact catalog, choose a book, inspect its local neighborhood, compare similarity scores, and view the selected title in a shared similarity map.

The current app includes:

- search over a curated demo catalog
- author-based filtering
- nearest-neighbor retrieval for a selected book
- score distribution analysis
- interactive 2D book similarity map

## Why This Project

The goal is to make retrieval behavior interpretable instead of treating it like a black box. Rather than only returning similar titles, the app also shows how the neighborhood is structured and how strongly related books score against the selected item.

## Repository Structure

- [app.py](app.py): Streamlit app
- [requirements.txt](requirements.txt): Python dependencies
- [data](data): compact demo catalog used by the app
- [notebooks/scalable_retrieval_project_gutenberg.ipynb](notebooks/scalable_retrieval_project_gutenberg.ipynb): notebook version of the project workflow
- [assets](assets): supporting retrieval and visualization images

## Tech Stack

- Python
- Streamlit
- Plotly
- pandas

## Run Locally

```bash
pip install -r requirements.txt
streamlit run app.py
```

## Notes

- The repository uses a compact demo dataset so the app stays lightweight and easy to deploy.
- Large embedding dumps and heavier experimental artifacts are intentionally excluded from this GitHub version.
