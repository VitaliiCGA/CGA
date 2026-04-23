import streamlit as st
from services.risk_manager import calculate_budget_plan
from utils.ui import render_hero, render_card


def render():
    render_hero("💰 Калькулятор бюджету", "Орієнтовна підказка, яку частину бюджету краще виділяти на одну ідею.")

    budget = st.number_input("Введи бюджет ($)", min_value=10.0, value=300.0, step=10.0)
    profile = st.selectbox("Стиль ризику", ["Обережний", "Помірний", "Агресивний"])

    result = calculate_budget_plan(budget, profile)

    col1, col2 = st.columns(2)

    with col1:
        render_card("Розмір позиції", f"{result['position_min']} $ – {result['position_max']} $ на одну ідею.")
        render_card("Ризик на одну угоду", f"До {result['risk_per_trade']} $ при вибраному стилі.")

    with col2:
        render_card("Порада", result["advice"])

    st.markdown("### Чого краще уникати")
    for item in result["avoid"]:
        st.write(f"- {item}")