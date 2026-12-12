import streamlit as st
import streamlit.components.v1 as components
from pathlib import Path

st.set_page_config(page_title="ASCEND", page_icon="🔷", layout="centered")
st.markdown(
    """<style>
    header, footer, #MainMenu {visibility:hidden}
    .stApp {background:#010309}
    .block-container {padding:0 !important; max-width:480px}
    </style>""",
    unsafe_allow_html=True,
)

html = (Path(__file__).parent / "index.html").read_text(encoding="utf-8")
components.html(html, height=1000, scrolling=True)
