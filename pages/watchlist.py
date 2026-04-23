import streamlit as st
import pandas as pd
from services.pair_selector import get_pairs, get_risk_label
from utils.ui import render_hero, render_risk_badge
from core.formatters import format_price



def init_watchlist():
    if "watchlist" not in st.session_state:
        st.session_state["watchlist"] = []


def render():
    render_hero(
        "⭐ Мій watchlist",
        "Додай цікаві пари в окремий список, щоб швидко повертатися до них."
    )

    init_watchlist()

    try:
        pairs = get_pairs(beginner_only=False, limit=30)
    except Exception as e:
        st.error(f"Не вдалося завантажити список пар: {e}")
        return

    raw_symbols = [p["raw_symbol"] for p in pairs]

    col1, col2 = st.columns([2, 1])

    with col1:
        selected_symbol = st.selectbox("Оберіть пару для watchlist", raw_symbols)

    with col2:
        st.write("")
        st.write("")
        if st.button("Додати в watchlist"):
            if selected_symbol not in st.session_state["watchlist"]:
                st.session_state["watchlist"].append(selected_symbol)
                st.success(f"{selected_symbol} додано.")
            else:
                st.info("Ця пара вже є у watchlist.")

    if not st.session_state["watchlist"]:
        st.info("Watchlist поки порожній. Додай хоча б одну пару.")
        return

    selected_pairs = [p for p in pairs if p["raw_symbol"] in st.session_state["watchlist"]]

    if not selected_pairs:
        st.warning("Не вдалося знайти дані для пар у watchlist.")
        return

    st.markdown("## Обрані пари")

    rows = []
    for pair in selected_pairs:
        rows.append({
            "Пара": pair["symbol"],
            "Ціна": format_price(pair["price"]),
            "24г зміна %": pair["change_24h"],
            "Ризик": f"{pair['risk_score']}% ({get_risk_label(pair['risk_score'])})",
            "Для новачка": "Так" if pair["beginner_friendly"] else "Ні",
        })

    st.dataframe(pd.DataFrame(rows), use_container_width=True)

    st.markdown("### Деталі")

    for pair in selected_pairs:
        st.markdown(f"#### {pair['symbol']}")
        st.write(f"Ціна: **{format_price(pair['price'])}**")
        st.write(f"Зміна за 24 години: **{pair['change_24h']}%**")
        render_risk_badge(get_risk_label(pair["risk_score"]))
        st.write(pair["why"])

        c1, c2, c3 = st.columns([1, 1, 2])

        with c1:
            if st.button("Аналізувати", key=f"analyze_{pair['raw_symbol']}"):
                st.session_state["selected_symbol_for_analysis"] = pair["raw_symbol"]
                st.session_state["go_to_analysis"] = True
                st.success(f"{pair['raw_symbol']} підготовлено для аналізу.")

        with c2:
            if st.button("Видалити", key=f"remove_{pair['raw_symbol']}"):
                st.session_state["watchlist"].remove(pair["raw_symbol"])
                st.rerun()

        st.divider()

    st.markdown("### Швидкі підказки")
    st.write("- Додавай сюди пари, які хочеш перевіряти регулярно.")
    st.write("- Кнопка **Аналізувати** підготує пару для сторінки аналізу сигналу.")
    st.write("- Для старту краще тримати 3–5 пар, а не дуже великий список.")