# A minimal Streamlit starter app that displays a title and a link to the Streamlit docs.
import streamlit as st

REPO_URL = "https://github.com/tech-gue/blank-app"
DOCS_URL = "https://docs.streamlit.io/"
GALLERY_URL = "https://streamlit.io/components"

CSS = """
<style>
:root {
  --accent: #ff4b4b;
  --accent-2: #ff8a5c;
  --card-bg: rgba(128, 128, 128, 0.08);
  --card-border: rgba(128, 128, 128, 0.25);
}
.lp-hero {
  background: linear-gradient(135deg, var(--accent), var(--accent-2));
  border-radius: 20px; padding: 3rem 2rem; text-align: center; color: #fff;
}
.lp-hero h1 { color: #fff; font-size: 2.8rem; margin: 0 0 .5rem; }
.lp-hero p { font-size: 1.2rem; margin: 0; opacity: .95; }
.lp-card {
  background: var(--card-bg); border: 1px solid var(--card-border);
  border-radius: 16px; padding: 1.5rem; height: 100%;
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.08); transition: transform .15s ease;
}
.lp-card:hover { transform: translateY(-4px); }
.lp-card .icon { font-size: 2rem; }
.lp-card h3 { margin: .5rem 0 .25rem; }
.lp-cta {
  border: 2px dashed var(--accent); border-radius: 16px;
  padding: 1.5rem; text-align: center;
}
</style>
"""


def inject_css():
    st.markdown(CSS, unsafe_allow_html=True)


def card(icon, title, text):
    return (
        f'<div class="lp-card"><div class="icon">{icon}</div>'
        f"<h3>{title}</h3><p>{text}</p></div>"
    )


def hero():
    st.markdown(
        '<div class="lp-hero"><h1>🎈 Build your app in minutes</h1>'
        "<p>A simple Streamlit template: write Python, get a web app.</p></div>",
        unsafe_allow_html=True,
    )
    st.write("")
    _, left, right, _ = st.columns([2, 1, 1, 2])
    left.link_button("Get started", DOCS_URL, type="primary", use_container_width=True)
    right.link_button("View on GitHub", REPO_URL, use_container_width=True)


def features():
    st.header("Why Streamlit?")
    items = [
        ("🐍", "Pure Python", "No front-end code needed. Turn scripts into apps."),
        ("🔥", "Hot reload", "Save the file and the app updates instantly."),
        ("🚀", "Deploy in one click", "Share your app with Streamlit Community Cloud."),
    ]
    for col, item in zip(st.columns(3), items):
        col.markdown(card(*item), unsafe_allow_html=True)


def how_it_works():
    st.header("How it works")
    steps = [
        ("1️⃣ Edit", "Change `streamlit_app.py` to build your page."),
        ("2️⃣ Save", "The app hot-reloads as soon as you save."),
        ("3️⃣ Share", "Deploy it and send the link to anyone."),
    ]
    for col, (title, text) in zip(st.columns(3), steps):
        col.subheader(title)
        col.write(text)


def faq():
    with st.expander("Try a widget"):
        name = st.text_input("What's your name?")
        if name:
            st.success(f"Hello, {name}! 👋")


def call_to_action():
    st.markdown(
        '<div class="lp-cta"><h3>Ready to build?</h3>'
        f'<p>Read the <a href="{DOCS_URL}">docs</a>, browse the '
        f'<a href="{GALLERY_URL}">component gallery</a>, or check the '
        f'<a href="{REPO_URL}#readme">README</a>.</p></div>',
        unsafe_allow_html=True,
    )


def footer():
    st.write("")
    st.caption("Released under the Apache License 2.0 · See LICENSE in the repo.")


def main():
    st.set_page_config(page_title="Blank app", page_icon="🎈", layout="wide")
    inject_css()
    hero()
    features()
    how_it_works()
    faq()
    call_to_action()
    footer()


main()
