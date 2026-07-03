import os
import sys
from datetime import datetime

import streamlit as st
import plotly.graph_objects as go
import streamlit.components.v1 as components

_APP_DIR = os.path.dirname(os.path.abspath(__file__))
if _APP_DIR not in sys.path:
    sys.path.insert(0, _APP_DIR)
from data.quotes import CATEGORIES, CATEGORY_ICONS, linkedin_share_text
from utils.quote_generator import generate as generate_quote
from utils.image_generator import render_quote_image


# ---------------------------------------------------------------------------
# Page config
# ---------------------------------------------------------------------------
st.set_page_config(
    page_title="AI Motivation Studio",
    page_icon="✨",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ---------------------------------------------------------------------------
# Load CSS
# ---------------------------------------------------------------------------
CSS_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "assets", "style.css")
with open(CSS_PATH) as f:
    st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

# ---------------------------------------------------------------------------
# Session state
# ---------------------------------------------------------------------------
if "category" not in st.session_state:
    st.session_state.category = CATEGORIES[2]  # Founder
if "current_quote" not in st.session_state:
    st.session_state.current_quote = None
if "favorites" not in st.session_state:
    st.session_state.favorites = []  # list of (quote, category, timestamp)
if "history" not in st.session_state:
    st.session_state.history = []  # list of category per generation
if "generation_count" not in st.session_state:
    st.session_state.generation_count = 0
if "category_counts" not in st.session_state:
    st.session_state.category_counts = {c: 0 for c in CATEGORIES}


def do_generate():
    cat = st.session_state.category
    quote = generate_quote(cat)
    st.session_state.current_quote = quote
    st.session_state.generation_count += 1
    st.session_state.category_counts[cat] += 1
    st.session_state.history.append(cat)


def save_favorite():
    if st.session_state.current_quote:
        entry = (st.session_state.current_quote, st.session_state.category,
                  datetime.now().strftime("%b %d, %H:%M"))
        if entry not in st.session_state.favorites:
            st.session_state.favorites.insert(0, entry)


# ---------------------------------------------------------------------------
# Sidebar
# ---------------------------------------------------------------------------
with st.sidebar:
    st.markdown('<div class="section-title">🪐 AI Motivation Studio</div>', unsafe_allow_html=True)
    st.caption("Founder-grade daily motivation, generated on demand.")

    st.markdown('<div class="section-title" style="margin-top:1.6rem;">🎯 Category</div>', unsafe_allow_html=True)
    selected = st.radio(
        "Choose a category",
        CATEGORIES,
        index=CATEGORIES.index(st.session_state.category),
        format_func=lambda c: f"{CATEGORY_ICONS.get(c, '✨')}  {c}",
        label_visibility="collapsed",
    )
    st.session_state.category = selected

    st.markdown('<div class="section-title" style="margin-top:1.8rem;">📊 Usage</div>', unsafe_allow_html=True)
    total = st.session_state.generation_count
    fav_count = len(st.session_state.favorites)

    col_a, col_b = st.columns(2)
    with col_a:
        st.markdown(
            f'<div class="metric-card"><div class="metric-label">Generated</div>'
            f'<div class="metric-value">{total}</div></div>',
            unsafe_allow_html=True,
        )
    with col_b:
        st.markdown(
            f'<div class="metric-card"><div class="metric-label">Favorites</div>'
            f'<div class="metric-value">{fav_count}</div></div>',
            unsafe_allow_html=True,
        )

    st.markdown('<div class="section-title" style="margin-top:1.8rem;">⭐ Saved Favorites</div>', unsafe_allow_html=True)
    if st.session_state.favorites:
        for q, cat, ts in st.session_state.favorites[:5]:
            st.markdown(
                f'<div class="fav-item">{CATEGORY_ICONS.get(cat,"✨")} <b>{cat}</b><br>{q}<br>'
                f'<span style="opacity:0.55;font-size:0.75rem;">{ts}</span></div>',
                unsafe_allow_html=True,
            )
        if len(st.session_state.favorites) > 5:
            st.caption(f"+{len(st.session_state.favorites) - 5} more saved")
    else:
        st.caption("No favorites yet — generate a quote and save it.")

# ---------------------------------------------------------------------------
# Hero Section
# ---------------------------------------------------------------------------
st.markdown(
    """
    <div class="hero-wrap">
        <div class="hero-badge">✨ AI-Powered Motivation Engine</div>
        <div class="hero-title">AI Motivation Studio</div>
        <p class="hero-subtitle">
            Premium, on-demand motivation for builders, founders, students and
            leaders — generated instantly, styled for sharing.
        </p>
    </div>
    """,
    unsafe_allow_html=True,
)

# ---------------------------------------------------------------------------
# Main layout
# ---------------------------------------------------------------------------
main_col, side_col = st.columns([2.1, 1], gap="large")

with main_col:
    icon = CATEGORY_ICONS.get(st.session_state.category, "✨")

    if st.session_state.current_quote is None:
        do_generate()

    st.markdown(
        f"""
        <div class="quote-card">
            <div class="quote-mark">"</div>
            <div class="quote-text">{st.session_state.current_quote}</div>
            <div class="quote-category">{icon} {st.session_state.category}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.write("")
    gen_col, fav_col, copy_col = st.columns(3)
    with gen_col:
        st.button("⚡ Generate Quote", on_click=do_generate, use_container_width=True)
    with fav_col:
        st.button("💜 Save Favorite", on_click=save_favorite, use_container_width=True)
    with copy_col:
        components.html(
            f"""
            <button id="copyBtn" style="
                width:100%; padding:0.62rem 0; border-radius:14px;
                background: rgba(255,255,255,0.06); color:#f5f4fa;
                border:1px solid rgba(255,255,255,0.12); font-weight:600;
                font-family: 'Inter', sans-serif; cursor:pointer; font-size:0.95rem;">
                📋 Copy Quote
            </button>
            <script>
            const btn = document.getElementById('copyBtn');
            btn.addEventListener('click', () => {{
                navigator.clipboard.writeText({st.session_state.current_quote!r});
                btn.innerText = '✅ Copied!';
                setTimeout(() => {{ btn.innerText = '📋 Copy Quote'; }}, 1500);
            }});
            </script>
            """,
            height=52,
        )

    st.write("")
    dl_col, li_col = st.columns(2)
    with dl_col:
        img_bytes = render_quote_image(
            st.session_state.current_quote, st.session_state.category, icon
        )
        st.download_button(
            "🖼️ Download as Image",
            data=img_bytes,
            file_name=f"motivation_{st.session_state.category.lower().replace(' ', '_')}.png",
            mime="image/png",
            use_container_width=True,
        )
    with li_col:
        with st.expander("💼 Share to LinkedIn"):
            li_text = linkedin_share_text(st.session_state.current_quote, st.session_state.category)
            st.text_area("Formatted post", li_text, height=140, label_visibility="collapsed")
            st.caption("Copy the text above and paste it into a new LinkedIn post.")

with side_col:
    st.markdown('<div class="glass-card">', unsafe_allow_html=True)
    st.markdown('<div class="section-title">📈 Metrics Dashboard</div>', unsafe_allow_html=True)

    labels = list(st.session_state.category_counts.keys())
    values = list(st.session_state.category_counts.values())

    fig = go.Figure(
        data=[
            go.Bar(
                x=values,
                y=labels,
                orientation="h",
                marker=dict(
                    color=values,
                    colorscale=[[0, "#3c1670"], [1, "#a86cff"]],
                    line=dict(width=0),
                ),
            )
        ]
    )
    fig.update_layout(
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font=dict(color="#f5f4fa", family="Inter"),
        margin=dict(l=0, r=10, t=10, b=10),
        height=280,
        xaxis=dict(showgrid=False, zeroline=False, color="#b7b0c9"),
        yaxis=dict(showgrid=False, zeroline=False, color="#f5f4fa"),
    )
    st.plotly_chart(fig, use_container_width=True, config={"displayModeBar": False})

    if st.session_state.generation_count > 0:
        top_cat = max(st.session_state.category_counts, key=st.session_state.category_counts.get)
        st.markdown(
            f'<div class="metric-card" style="margin-top:0.6rem;">'
            f'<div class="metric-label">Most Generated</div>'
            f'<div class="metric-value" style="font-size:1.3rem;">'
            f'{CATEGORY_ICONS.get(top_cat,"✨")} {top_cat}</div></div>',
            unsafe_allow_html=True,
        )
    st.markdown('</div>', unsafe_allow_html=True)

# ---------------------------------------------------------------------------
# Footer
# ---------------------------------------------------------------------------
st.write("")
st.markdown(
    '<p style="text-align:center; color:#6f6884; font-size:0.8rem; padding:1.5rem 0;">'
    "AI Motivation Studio · Built with Streamlit · Premium Founder Dashboard UI</p>",
    unsafe_allow_html=True,
)
