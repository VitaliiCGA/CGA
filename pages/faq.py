import json
import streamlit as st

def load_faq():
    with open("data/starter_faq.json", "r", encoding="utf-8") as f:
        return json.load(f)

def render():
    st.title("❓ FAQ для новачка")

    faq = load_faq()

    for item in faq:
        with st.expander(item["question"]):
            st.write(item["answer"])