import streamlit as st
import streamlit.components.v1 as components
from pathlib import Path

st.set_page_config(page_title="ASCEND", page_icon="🔷", layout="wide")
st.markdown(
    """<style>
    header, footer, #MainMenu {visibility:hidden}
    .stApp {background:#010309}
    .block-container {padding:0 !important; max-width:none}
    </style>""",
    unsafe_allow_html=True,
)

base = Path(__file__).parent
html = (base / "index.html").read_text(encoding="utf-8")
css = (base / "layout.css").read_text(encoding="utf-8")
js = (base / "layout.js").read_text(encoding="utf-8")
html = html.replace("</head>", "<style>" + css + "</style></head>")
html = html.replace("</body>", "<script>" + js + "</script></body>")
components.html(html, height=950, scrolling=True)
