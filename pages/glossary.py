import json
import streamlit as st
from utils.ui import render_hero, render_card


def load_glossary():
    with open("data/glossary.json", "r", encoding="utf-8") as f:
        return json.load(f)


def render():
    render_hero("📖 Словник трейдера", "Пояснення крипто-термінів простою мовою, майже як для дитини.")

    glossary = load_glossary()
    terms = [item["term"] for item in glossary]

    selected_term = st.selectbox("Оберіть термін", terms)
    selected = next(item for item in glossary if item["term"] == selected_term)

    render_card("Просто", selected["simple_explanation"])
    render_card("Як для дитини", selected["child_explanation"])
    render_card("Приклад", selected["example"])