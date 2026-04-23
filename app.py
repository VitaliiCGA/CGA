import streamlit as st
from pages import (
    home,
    glossary,
    pairs,
    signal_analysis,
    learning_scenarios,
    budget_calculator,
    faq,
    beginner_plan,
    watchlist,
)
from utils.ui import apply_global_styles

st.set_page_config(
    page_title="CGA",
    page_icon="📘",
    layout="wide"
)

apply_global_styles()

st.sidebar.title("📘 CGA")
st.sidebar.caption("Crypto Guide AI")
st.sidebar.markdown("Навчальний помічник для новачків у криптотрейдингу.")

page = st.sidebar.radio(
    "Навігація",
    [
        "Головна",
        "Словник трейдера",
        "Рекомендовані пари",
        "Мій watchlist",
        "Аналіз сигналу",
        "Навчальні сценарії",
        "План дії для новачка",
        "Калькулятор бюджету",
        "FAQ"
    ]
)

if page == "Головна":
    home.render()
elif page == "Словник трейдера":
    glossary.render()
elif page == "Рекомендовані пари":
    pairs.render()
elif page == "Мій watchlist":
    watchlist.render()
elif page == "Аналіз сигналу":
    signal_analysis.render()
elif page == "Навчальні сценарії":
    learning_scenarios.render()
elif page == "План дії для новачка":
    beginner_plan.render()
elif page == "Калькулятор бюджету":
    budget_calculator.render()
elif page == "FAQ":
    faq.render()