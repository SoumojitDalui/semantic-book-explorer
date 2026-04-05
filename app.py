from __future__ import annotations

import html
import json
import random
from pathlib import Path

import pandas as pd
import plotly.express as px
import streamlit as st


st.set_page_config(
    page_title="Semantic Book Explorer",
    page_icon="📚",
    layout="wide",
)

st.markdown(
    """
    <style>
    .hero-title {
        color: #f7f8fb;
        font-size: 3rem;
        font-weight: 700;
        line-height: 1.05;
        margin: 0;
    }
    .hero-subtitle {
        color: #b5becd;
        font-size: 1.02rem;
        max-width: 62rem;
        margin-top: 0;
        margin-bottom: 1.35rem;
    }
    .st-key-help_button {
        display: flex;
        justify-content: flex-end;
        width: 100%;
    }
    .st-key-help_button button {
        min-height: 40px;
        padding: 0.32rem 0.95rem;
        border-radius: 8px;
        font-weight: 600;
        font-size: 0.95rem;
    }
    .field-label-wrap {
        margin: 0 0 0.25rem 0;
    }
    .field-label {
        color: rgb(250, 250, 250);
        font-size: 0.875rem;
        font-weight: 600;
        line-height: 1.4;
        display: inline-flex;
        align-items: center;
        gap: 0.25rem;
        margin: 0;
    }
    .field-help {
        display: inline-flex;
        align-items: center;
        justify-content: center;
        width: 1rem;
        height: 1rem;
        border-radius: 999px;
        border: 1px solid rgba(148, 163, 184, 0.55);
        color: rgb(250, 250, 250);
        font-size: 0.72rem;
        line-height: 1;
        cursor: help;
        opacity: 0.85;
    }
    .st-key-search_controls {
        border: 1px solid rgba(103, 122, 155, 0.28);
        border-radius: 16px;
        padding: 1rem;
        margin-bottom: 1.15rem;
    }
    .selected-book-field {
        margin-top: 0.95rem;
    }
    .st-key-desktop_controls {
        display: block;
    }
    .st-key-mobile_controls {
        display: none;
    }
    .surprise-button-wrap {
        min-height: 100%;
        display: flex;
        align-items: flex-end;
    }
    .st-key-surprise_button_desktop button,
    .st-key-surprise_button_mobile button {
        min-height: 40px;
        padding: 0.32rem 0.7rem;
        border-radius: 8px;
        font-weight: 600;
        font-size: 0.95rem;
    }
    .stat-card {
        background: linear-gradient(180deg, rgba(33, 37, 46, 0.96), rgba(24, 26, 34, 0.96));
        border: 1px solid rgba(103, 122, 155, 0.22);
        border-radius: 18px;
        padding: 12px 16px;
        box-shadow: inset 0 1px 0 rgba(255,255,255,0.03);
        display: flex;
        flex-direction: column;
        gap: 6px;
    }
    .stat-label {
        color: #91a0b6;
        font-size: 0.76rem;
        text-transform: uppercase;
        letter-spacing: 0.08em;
        margin: 0;
        line-height: 1.1;
        text-align: center;
    }
    .stat-value {
        color: #f7f8fb;
        font-size: 1.55rem;
        font-weight: 700;
        line-height: 1.05;
        margin: 0;
        text-align: center;
    }
    .stat-label-help {
        display: inline-flex;
        align-items: center;
        justify-content: center;
        width: 1rem;
        height: 1rem;
        border-radius: 999px;
        border: 1px solid rgba(148, 163, 184, 0.55);
        color: rgb(250, 250, 250);
        font-size: 0.72rem;
        line-height: 1;
        cursor: help;
        opacity: 0.85;
        margin-left: 0.35rem;
    }
    .panel-card {
        background: linear-gradient(180deg, rgba(26, 30, 39, 0.98), rgba(19, 22, 29, 0.98));
        border: 1px solid rgba(103, 122, 155, 0.24);
        border-radius: 18px;
        padding: 18px 20px;
    }
    .chart-panel {
        background: linear-gradient(180deg, rgba(26, 30, 39, 0.98), rgba(19, 22, 29, 0.98));
        border: 1px solid rgba(103, 122, 155, 0.24);
        border-radius: 18px;
        padding: 18px 20px;
    }
    .st-key-score_distribution_panel,
    .st-key-map_panel,
    .st-key-score_distribution_panel_mobile,
    .st-key-map_panel_mobile {
        background: linear-gradient(180deg, rgba(26, 30, 39, 0.98), rgba(19, 22, 29, 0.98));
        border: 1px solid rgba(103, 122, 155, 0.24);
        border-radius: 18px;
        padding: 18px 20px;
    }
    .results-section {
        margin-top: 1.15rem;
    }
    .summary-strip {
        background: linear-gradient(180deg, rgba(26, 30, 39, 0.98), rgba(19, 22, 29, 0.98));
        border: 1px solid rgba(103, 122, 155, 0.24);
        border-radius: 18px;
        padding: 16px 18px;
        display: flex;
        align-items: center;
        justify-content: space-between;
        gap: 1.25rem;
        margin-bottom: 1.1rem;
    }
    .summary-strip-left {
        min-width: 0;
        flex: 1 1 auto;
    }
    .summary-strip-kicker {
        color: #91a0b6;
        font-size: 0.76rem;
        text-transform: uppercase;
        letter-spacing: 0.08em;
        margin: 0 0 0.35rem 0;
        line-height: 1.1;
    }
    .summary-strip-title {
        color: #f7f8fb;
        font-size: 1.15rem;
        font-weight: 700;
        line-height: 1.3;
        margin: 0 0 0.3rem 0;
    }
    .summary-strip-meta {
        color: #c8d0dd;
        font-size: 0.95rem;
        line-height: 1.4;
        margin: 0;
    }
    .summary-strip-right {
        display: flex;
        align-items: stretch;
        gap: 1rem;
        flex: 0 0 auto;
    }
    .summary-strip-metric {
        min-width: 8.75rem;
        padding-left: 1rem;
        border-left: 1px solid rgba(103, 122, 155, 0.24);
    }
    .summary-strip-metric-label {
        color: #91a0b6;
        font-size: 0.72rem;
        text-transform: uppercase;
        letter-spacing: 0.08em;
        margin: 0 0 0.25rem 0;
    }
    .summary-strip-metric-value {
        color: #f7f8fb;
        font-size: 1.05rem;
        font-weight: 700;
        line-height: 1.2;
        margin: 0;
    }
    .neighbor-summary-row {
        margin-top: 1rem;
    }
    .neighbor-panels-row {
        margin-top: 1rem;
    }
    .map-section {
        margin-top: 0;
    }
    .st-key-chart_row_mobile {
        display: none;
    }
    .panel-label {
        color: #91a0b6;
        font-size: 0.76rem;
        text-transform: uppercase;
        letter-spacing: 0.08em;
        margin: 0 0 0.4rem 0;
        line-height: 1.1;
    }
    .book-title {
        color: #f7f8fb;
        font-size: 1.65rem;
        font-weight: 700;
        line-height: 1.12;
        margin: 0 0 0.75rem 0;
    }
    .book-meta-list {
        display: grid;
        gap: 0.55rem;
    }
    .book-meta-row {
        display: grid;
        grid-template-columns: 7.5rem 1fr;
        gap: 0.8rem;
        align-items: start;
    }
    .book-meta-key {
        color: #91a0b6;
        font-size: 0.85rem;
        text-transform: uppercase;
        letter-spacing: 0.07em;
    }
    .book-meta-value {
        color: #eef2f7;
        font-size: 1rem;
        line-height: 1.45;
    }
    .neighbor-list {
        display: grid;
        gap: 0.8rem;
    }
    .neighbor-item {
        background: rgba(35, 40, 50, 0.7);
        border: 1px solid rgba(103, 122, 155, 0.18);
        border-radius: 14px;
        padding: 0.85rem 0.95rem;
        display: grid;
        gap: 0.2rem;
    }
    .neighbor-item-header {
        display: flex;
        align-items: center;
        justify-content: space-between;
        gap: 0.8rem;
    }
    .neighbor-title {
        color: #f7f8fb;
        font-size: 1rem;
        font-weight: 600;
        line-height: 1.3;
        margin: 0;
    }
    .neighbor-score {
        color: #8ab8ff;
        font-size: 0.9rem;
        font-weight: 600;
        white-space: nowrap;
    }
    .neighbor-author {
        color: #c8d0dd;
        font-size: 0.95rem;
        line-height: 1.4;
        margin: 0;
    }
    .neighbor-meta-label {
        color: #91a0b6;
        font-size: 0.74rem;
        text-transform: uppercase;
        letter-spacing: 0.07em;
        margin-right: 0.35rem;
    }
    .help-section {
        margin: 0 0 0.8rem 0;
    }
    .help-section:last-child {
        margin-bottom: 0;
    }
    .help-section-title {
        color: #f7f8fb;
        font-size: 1rem;
        font-weight: 700;
        margin: 0 0 0.25rem 0;
    }
    .help-section-list {
        margin: 0;
        padding-left: 1.1rem;
        color: #dbe2ee;
    }
    .help-section-list li {
        margin: 0 0 0.35rem 0;
        line-height: 1.4;
    }
    .stTabs [data-baseweb="tab-list"] {
        gap: 10px;
        margin-top: 24px;
        margin-bottom: 0;
    }
    .stTabs [data-baseweb="tab"] {
        background: transparent !important;
        border: none !important;
        border-radius: 0;
        padding: 10px 14px 12px 14px;
    }
    .stTabs [aria-selected="true"] {
        background: transparent !important;
        border: none !important;
    }
    .stTabs [data-baseweb="tab-panel"] {
        padding-top: 10px;
    }
    .stTabs [data-baseweb="tab-border"] {
        display: none;
    }
    @media (max-width: 1179px) {
        .summary-strip {
            flex-direction: column;
            align-items: stretch;
        }
        .summary-strip-right {
            gap: 0.75rem;
            flex-wrap: wrap;
        }
        .summary-strip-metric {
            min-width: 0;
            flex: 1 1 10rem;
        }
        .st-key-search_controls {
            padding-top: 0.45rem;
        }
        .st-key-desktop_controls {
            display: none;
        }
        .st-key-mobile_controls {
            display: block;
        }
        .st-key-mobile_controls > div[data-testid="stVerticalBlock"] {
            gap: 0;
        }
        .st-key-mobile_search_field,
        .st-key-mobile_author_field,
        .st-key-mobile_neighbor_field,
        .st-key-mobile_selected_field,
        .st-key-mobile_surprise_field {
            margin: 0 0 0.85rem 0 !important;
            padding: 0 !important;
        }
        .st-key-mobile_search_field .field-label-wrap,
        .st-key-mobile_author_field .field-label-wrap,
        .st-key-mobile_neighbor_field .field-label-wrap,
        .st-key-mobile_selected_field .field-label-wrap {
            margin: 0 0 0.35rem 0 !important;
        }
        .selected-book-field {
            margin-top: 0;
        }
        .st-key-chart_row_desktop {
            display: none;
        }
        .st-key-chart_row_mobile {
            display: block;
        }
        .st-key-chart_row_mobile > div[data-testid="stVerticalBlock"] {
            gap: 0;
        }
        .st-key-selected_summary_block,
        .st-key-score_distribution_block_mobile {
            margin-bottom: 1.1rem;
        }
    }
    @media (min-width: 1180px) {
        .help-section-list li {
            white-space: nowrap;
        }
    }
    </style>
    """,
    unsafe_allow_html=True,
)

APP_DIR = Path(__file__).resolve().parent
DATA_PATH = APP_DIR / "data" / "book_catalog_demo.json"
NEIGHBOR_OPTIONS = list(range(3, 11))

HELP_CONTENT = """
<div class="help-section">
  <div class="help-section-title">Search</div>
  <ul class="help-section-list">
    <li><strong>Search</strong> narrows the catalog by title, author, or year-like text.</li>
    <li><strong>Author filter</strong> is a stricter author-only filter layered on top of the main search.</li>
    <li><strong>Similar books</strong> controls how many nearest neighbors are used in the charts and summary metrics.</li>
  </ul>
</div>
<div class="help-section">
  <div class="help-section-title">Selection</div>
  <ul class="help-section-list">
    <li><strong>Selected book</strong> is the current anchor item used for nearest-neighbor retrieval.</li>
    <li><strong>Surprise me</strong> picks a random book from the currently filtered catalog.</li>
  </ul>
</div>
<div class="help-section">
  <div class="help-section-title">Results</div>
  <ul class="help-section-list">
    <li>The top strip summarizes the selected book and the current neighborhood statistics.</li>
    <li><strong>Score distribution</strong> compares similarity values across the displayed neighbors.</li>
    <li><strong>Book similarity map</strong> shows the selected book, its neighbors, and the rest of the filtered catalog in a shared 2D view.</li>
  </ul>
</div>
"""


@st.cache_data(show_spinner=False)
def load_catalog() -> tuple[dict, pd.DataFrame, dict]:
    payload = json.loads(DATA_PATH.read_text(encoding="utf-8"))
    books = payload["books"]
    df = pd.DataFrame(
        [
            {
                "book_id": book["book_id"],
                "title": book["title"],
                "author": book["author"],
                "language": book["language"],
                "year": book["year"],
                "x": book["x"],
                "y": book["y"],
                "search_text": f"{book['title']} {book['author']} {book['year']}",
            }
            for book in books
        ]
    )
    lookup = {book["book_id"]: book for book in books}
    return payload["summary"], df, lookup


def format_option(book_id: str, lookup: dict) -> str:
    book = lookup[book_id]
    raw_year = str(book.get("year", "")).strip()
    year = f" ({raw_year})" if raw_year and raw_year != "-" else ""
    return f"{book['title']} — {book['author']}{year}"


def choose_default_book_id(lookup: dict, top_k: int = 5) -> str:
    def average_neighbor_score(book: dict) -> float:
        neighbors = book.get("neighbors", [])[:top_k]
        if not neighbors:
            return float("-inf")
        return sum(item["score"] for item in neighbors) / len(neighbors)

    return max(lookup.values(), key=average_neighbor_score)["book_id"]


def sync_text(source_key: str, shared_key: str, sibling_key: str) -> None:
    value = st.session_state.get(source_key, "")
    st.session_state[shared_key] = value
    st.session_state[sibling_key] = value


def sync_int(source_key: str, shared_key: str, sibling_key: str) -> None:
    value = int(st.session_state.get(source_key, NEIGHBOR_OPTIONS[2]))
    st.session_state[shared_key] = value
    st.session_state[sibling_key] = value


def sync_selection(source_key: str, sibling_key: str) -> None:
    value = st.session_state.get(source_key)
    st.session_state["selected_book_id"] = value
    st.session_state[sibling_key] = value


def choose_surprise(options: list[str]) -> None:
    if not options:
        return
    selection = random.choice(options)
    st.session_state["selected_book_id"] = selection
    st.session_state["selected_book_id_desktop"] = selection
    st.session_state["selected_book_id_mobile"] = selection


def render_stat_card(label: str, value: str, help_text: str) -> None:
    st.markdown(
        f"""
        <div class="stat-card">
          <p class="stat-label">{html.escape(label)}<span class="stat-label-help" title="{html.escape(help_text)}">?</span></p>
          <p class="stat-value">{html.escape(value)}</p>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_selected_summary_strip(book: dict, neighbors: list[dict], neighbor_df: pd.DataFrame) -> None:
    top_score = f"{neighbors[0]['score']:.3f}" if neighbors else "n/a"
    average_score = f"{neighbor_df['score'].mean():.3f}" if not neighbor_df.empty else "n/a"
    score_range = (
        f"{neighbor_df['score'].min():.3f}-{neighbor_df['score'].max():.3f}"
        if not neighbor_df.empty
        else "n/a"
    )
    neighbor_authors = f"{neighbor_df['author'].nunique():,}/{len(neighbor_df):,}" if not neighbor_df.empty else "0/0"
    st.markdown(
        f"""
        <div class="summary-strip">
          <div class="summary-strip-left">
            <p class="summary-strip-kicker">Selected book</p>
            <p class="summary-strip-title">{html.escape(book['title'])}</p>
          </div>
          <div class="summary-strip-right">
            <div class="summary-strip-metric">
              <p class="summary-strip-metric-label">Best similarity</p>
              <p class="summary-strip-metric-value">{top_score}</p>
            </div>
            <div class="summary-strip-metric">
              <p class="summary-strip-metric-label">Average similarity</p>
              <p class="summary-strip-metric-value">{average_score}</p>
            </div>
            <div class="summary-strip-metric">
              <p class="summary-strip-metric-label">Score range</p>
              <p class="summary-strip-metric-value">{score_range}</p>
            </div>
            <div class="summary-strip-metric">
              <p class="summary-strip-metric-label">Neighbor authors</p>
              <p class="summary-strip-metric-value">{neighbor_authors}</p>
            </div>
          </div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_score_distribution_chart(
    neighbor_df: pd.DataFrame,
    chart_key: str,
    compact_labels: bool = False,
) -> None:
    chart_df = neighbor_df.copy()
    chart_df["rank"] = range(1, len(chart_df) + 1)
    def wrap_label(value: str, width: int = 34) -> str:
        words = value.split()
        lines: list[str] = []
        current: list[str] = []
        current_len = 0
        for word in words:
            projected = current_len + (1 if current else 0) + len(word)
            if current and projected > width:
                lines.append(" ".join(current))
                current = [word]
                current_len = len(word)
            else:
                current.append(word)
                current_len = projected
        if current:
            lines.append(" ".join(current))
        return "<br>".join(lines)

    def compact_label(value: str, width: int = 18) -> str:
        return value if len(value) <= width else value[: width - 3].rstrip() + "..."

    if compact_labels:
        chart_df["label"] = chart_df.apply(
            lambda row: f"{row['rank']}. {compact_label(row['title'])}",
            axis=1,
        )
    else:
        chart_df["label"] = chart_df["title"].apply(wrap_label)
    chart_df = chart_df.sort_values("score", ascending=True)
    fig = px.bar(
        chart_df,
        x="score",
        y="label",
        orientation="h",
        text="score",
        color="score",
        color_continuous_scale=["#2b6cb0", "#50c2c9"],
        labels={"score": "Similarity", "label": ""},
        title=None,
    )
    fig.update_traces(
        texttemplate="%{x:.3f}",
        textposition="outside",
        marker_line_width=0,
        cliponaxis=False,
        hovertemplate="<b>%{y}</b><br>Similarity: %{x:.3f}<extra></extra>",
    )
    fig.update_layout(
        height=520,
        margin=dict(l=0, r=28, t=10, b=0),
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(20,23,30,0.92)",
        font=dict(color="#e7ecf3"),
        coloraxis_showscale=False,
        xaxis_title="Similarity",
        yaxis_title=None,
    )
    fig.update_xaxes(
        showgrid=True,
        gridcolor="rgba(103, 122, 155, 0.16)",
        zeroline=False,
        range=[0, 1.08],
    )
    fig.update_yaxes(showgrid=False)
    st.plotly_chart(fig, use_container_width=True, key=chart_key)


def render_neighbors_panel(neighbors: list[dict]) -> None:
    items = "".join(
        f"""
        <div class="neighbor-item">
          <div class="neighbor-item-header">
            <p class="neighbor-title">{html.escape(item['title'])}</p>
            <span class="neighbor-score"><span class="neighbor-meta-label">Similarity</span>{item['score']:.3f}</span>
          </div>
          <p class="neighbor-author"><span class="neighbor-meta-label">Author</span>{html.escape(item['author'])}</p>
        </div>
        """
        for item in neighbors
    )
    st.markdown(
        f"""
        <div class="panel-card">
          <p class="panel-label">Nearest neighbors</p>
          <div class="neighbor-list">{items}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )


@st.dialog("Help", width="large")
def render_help_dialog() -> None:
    st.markdown(HELP_CONTENT, unsafe_allow_html=True)


summary, catalog, lookup = load_catalog()
DEFAULT_BOOK_ID = choose_default_book_id(lookup)

st.session_state.setdefault("search_text", "")
st.session_state.setdefault("author_filter", "")
st.session_state.setdefault("neighbor_count", 5)
st.session_state.setdefault("selected_book_id", DEFAULT_BOOK_ID)
st.session_state.setdefault("search_text_desktop", st.session_state["search_text"])
st.session_state.setdefault("search_text_mobile", st.session_state["search_text"])
st.session_state.setdefault("author_filter_desktop", st.session_state["author_filter"])
st.session_state.setdefault("author_filter_mobile", st.session_state["author_filter"])
st.session_state.setdefault("neighbor_count_desktop", st.session_state["neighbor_count"])
st.session_state.setdefault("neighbor_count_mobile", st.session_state["neighbor_count"])
st.session_state.setdefault("selected_book_id_desktop", st.session_state["selected_book_id"])
st.session_state.setdefault("selected_book_id_mobile", st.session_state["selected_book_id"])

search_text = st.session_state.get("search_text", "")
author_filter = st.session_state.get("author_filter", "")

filtered = catalog.copy()
if search_text:
    filtered = filtered[filtered["search_text"].str.contains(search_text, case=False, na=False)]
if author_filter:
    filtered = filtered[filtered["author"].str.contains(author_filter, case=False, na=False)]
has_matches = not filtered.empty
options = filtered["book_id"].tolist() if has_matches else []
selected_options = options if has_matches else catalog["book_id"].tolist()
if has_matches and st.session_state["selected_book_id"] not in options:
    st.session_state["selected_book_id"] = options[0]
    st.session_state["selected_book_id_desktop"] = options[0]
    st.session_state["selected_book_id_mobile"] = options[0]

hero_title_col, hero_help_col = st.columns([1, 0.14], vertical_alignment="center")
with hero_title_col:
    st.markdown('<div class="hero-title">Semantic Book Explorer</div>', unsafe_allow_html=True)
with hero_help_col:
    if st.button("Help", key="help_button"):
        render_help_dialog()
st.markdown(
    '<div class="hero-subtitle">Explore a compact semantic book catalog with nearest-neighbor discovery, metadata filters, and a 2D embedding map.</div>',
    unsafe_allow_html=True,
)

with st.container(key="search_controls"):
    with st.container(key="desktop_controls"):
        search_col, author_col, neighbor_col, surprise_col = st.columns([2.2, 1.7, 1.05, 0.95])
        with search_col:
            st.markdown(
                '<div class="field-label-wrap"><label class="field-label">Search <span class="field-help" title="Search title, author, or other book text to narrow the catalog.">?</span></label></div>',
                unsafe_allow_html=True,
            )
            st.text_input(
                "Search",
                key="search_text_desktop",
                label_visibility="collapsed",
                on_change=sync_text,
                args=("search_text_desktop", "search_text", "search_text_mobile"),
            )
        with author_col:
            st.markdown(
                '<div class="field-label-wrap"><label class="field-label">Author filter</label></div>',
                unsafe_allow_html=True,
            )
            st.text_input(
                "Author filter",
                key="author_filter_desktop",
                label_visibility="collapsed",
                on_change=sync_text,
                args=("author_filter_desktop", "author_filter", "author_filter_mobile"),
            )
        with neighbor_col:
            st.markdown(
                '<div class="field-label-wrap"><label class="field-label">Similar books</label></div>',
                unsafe_allow_html=True,
            )
            st.selectbox(
                "Similar books",
                NEIGHBOR_OPTIONS,
                key="neighbor_count_desktop",
                label_visibility="collapsed",
                on_change=sync_int,
                args=("neighbor_count_desktop", "neighbor_count", "neighbor_count_mobile"),
            )
        with surprise_col:
            st.markdown('<div class="field-label-wrap"><label class="field-label">Explore</label></div>', unsafe_allow_html=True)
            with st.container(key="surprise_button_wrap_desktop"):
                if st.button("Surprise me", key="surprise_button_desktop", use_container_width=True):
                    if has_matches:
                        choose_surprise(options)
                        st.rerun()
        with st.container(key="selected_book_field_desktop"):
            st.markdown(
                '<div class="selected-book-field"><div class="field-label-wrap"><label class="field-label">Selected book</label></div></div>',
                unsafe_allow_html=True,
            )
            st.selectbox(
                "Selected book",
                options=selected_options,
                index=selected_options.index(st.session_state["selected_book_id"]),
                format_func=lambda item: format_option(item, lookup),
                key="selected_book_id_desktop",
                label_visibility="collapsed",
                on_change=sync_selection,
                args=("selected_book_id_desktop", "selected_book_id_mobile"),
            )

    with st.container(key="mobile_controls"):
        with st.container(key="mobile_search_field"):
            st.markdown(
                '<div class="field-label-wrap"><label class="field-label">Search <span class="field-help" title="Search title, author, or other book text to narrow the catalog.">?</span></label></div>',
                unsafe_allow_html=True,
            )
            st.text_input(
                "Search",
                key="search_text_mobile",
                label_visibility="collapsed",
                on_change=sync_text,
                args=("search_text_mobile", "search_text", "search_text_desktop"),
            )
        with st.container(key="mobile_author_field"):
            st.markdown(
                '<div class="field-label-wrap"><label class="field-label">Author filter</label></div>',
                unsafe_allow_html=True,
            )
            st.text_input(
                "Author filter",
                key="author_filter_mobile",
                label_visibility="collapsed",
                on_change=sync_text,
                args=("author_filter_mobile", "author_filter", "author_filter_desktop"),
            )
        with st.container(key="mobile_neighbor_field"):
            st.markdown(
                '<div class="field-label-wrap"><label class="field-label">Similar books</label></div>',
                unsafe_allow_html=True,
            )
            st.selectbox(
                "Similar books",
                NEIGHBOR_OPTIONS,
                key="neighbor_count_mobile",
                label_visibility="collapsed",
                on_change=sync_int,
                args=("neighbor_count_mobile", "neighbor_count", "neighbor_count_desktop"),
            )
        with st.container(key="mobile_selected_field"):
            st.markdown(
                '<div class="field-label-wrap"><label class="field-label">Selected book</label></div>',
                unsafe_allow_html=True,
            )
            st.selectbox(
                "Selected book",
                options=selected_options,
                index=selected_options.index(st.session_state["selected_book_id"]),
                format_func=lambda item: format_option(item, lookup),
                key="selected_book_id_mobile",
                label_visibility="collapsed",
                on_change=sync_selection,
                args=("selected_book_id_mobile", "selected_book_id_desktop"),
            )
        with st.container(key="mobile_surprise_field"):
            if st.button("Surprise me", key="surprise_button_mobile", use_container_width=True):
                if has_matches:
                    choose_surprise(options)
                    st.rerun()

if not has_matches:
    st.warning("No books match the current filters.")
    st.stop()

selected_book_id = st.session_state["selected_book_id"]
neighbor_count = int(st.session_state["neighbor_count"])
selected = lookup[selected_book_id]
neighbors = selected["neighbors"][:neighbor_count]
neighbor_df = pd.DataFrame(neighbors)

with st.container(key="stats_row"):
    stat_col1, stat_col2 = st.columns(2)
    with stat_col1:
        render_stat_card(
            "Filtered authors",
            f"{filtered['author'].nunique():,}/{summary['authors']:,}",
            "Unique authors in the current filtered catalog",
        )
    with stat_col2:
        render_stat_card(
            "Filtered books",
            f"{len(filtered):,}/{summary['num_books']:,}",
            "Candidate books after current filters",
        )

st.markdown('<div class="results-section">', unsafe_allow_html=True)
render_selected_summary_strip(selected, neighbors, neighbor_df)

plot_df = filtered[["book_id", "title", "author", "x", "y"]].copy()
plot_df["group"] = "Catalog"
plot_df.loc[plot_df["book_id"].isin(neighbor_df["book_id"]), "group"] = "Neighbors"
plot_df.loc[plot_df["book_id"] == selected_book_id, "group"] = "Selected"
neighbor_scores = {item["book_id"]: item["score"] for item in neighbors}
plot_df["similarity"] = plot_df["book_id"].map(neighbor_scores)

fig = px.scatter(
    plot_df,
    x="x",
    y="y",
    color="group",
    hover_name="title",
    hover_data={
        "author": True,
        "similarity": ":.3f",
        "x": False,
        "y": False,
        "book_id": False,
    },
    category_orders={"group": ["Selected", "Neighbors", "Catalog"]},
    color_discrete_map={
        "Catalog": "#9aa7b4",
        "Neighbors": "#4db6ac",
        "Selected": "#ff5b5b",
    },
    title=None,
)
fig.update_traces(
    marker=dict(size=7, opacity=0.52, line=dict(width=0)),
    selector=dict(name="Catalog"),
)
fig.update_traces(
    marker=dict(size=10, opacity=0.95, line=dict(width=1.2, color="rgba(255,255,255,0.22)")),
    selector=dict(name="Neighbors"),
)
fig.update_traces(
    marker=dict(size=12, opacity=1.0, line=dict(width=1.6, color="#ffd0d0")),
    selector=dict(name="Selected"),
)
fig.update_layout(
    height=520,
    margin=dict(l=0, r=0, t=10, b=0),
    paper_bgcolor="rgba(0,0,0,0)",
    plot_bgcolor="rgba(20,23,30,0.92)",
    font=dict(color="#e7ecf3"),
    legend_title_text="Group",
)
fig.update_xaxes(
    showgrid=True,
    gridcolor="rgba(103, 122, 155, 0.16)",
    zeroline=False,
    title="Projection 1",
)
fig.update_yaxes(
    showgrid=True,
    gridcolor="rgba(103, 122, 155, 0.16)",
    zeroline=False,
    title="Projection 2",
)
selected_point = plot_df.loc[plot_df["book_id"] == selected_book_id].iloc[0]
fig.add_annotation(
    x=selected_point["x"],
    y=selected_point["y"],
    text="Selected book",
    showarrow=True,
    arrowhead=2,
    arrowsize=1,
    arrowwidth=1.2,
    arrowcolor="#ff8f8f",
    ax=34,
    ay=-34,
    font=dict(color="#f7f8fb", size=12),
    bgcolor="rgba(23, 27, 35, 0.92)",
    bordercolor="rgba(255, 143, 143, 0.35)",
    borderwidth=1,
)
with st.container(key="chart_row_desktop"):
    score_col, map_col = st.columns([0.95, 1.35])
    with score_col:
        with st.container(key="score_distribution_panel"):
            st.markdown('<p class="panel-label">Score distribution</p>', unsafe_allow_html=True)
            render_score_distribution_chart(
                neighbor_df,
                chart_key="score_distribution_chart_desktop",
            )
    with map_col:
        with st.container(key="map_panel"):
            st.markdown('<div class="map-section"><p class="panel-label">Book similarity map</p></div>', unsafe_allow_html=True)
            st.plotly_chart(fig, use_container_width=True, key="book_similarity_map_desktop")

with st.container(key="chart_row_mobile"):
    with st.container(key="score_distribution_panel_mobile"):
        st.markdown('<p class="panel-label">Score distribution</p>', unsafe_allow_html=True)
        render_score_distribution_chart(
            neighbor_df,
            chart_key="score_distribution_chart_mobile",
            compact_labels=True,
        )
    with st.container(key="map_panel_mobile"):
        st.markdown('<div class="map-section"><p class="panel-label">Book similarity map</p></div>', unsafe_allow_html=True)
        st.plotly_chart(fig, use_container_width=True, key="book_similarity_map_mobile")
st.markdown("</div>", unsafe_allow_html=True)
