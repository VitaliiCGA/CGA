import streamlit as st
import pandas as pd
from services.pair_selector import get_risk_label
from utils.ui import render_hero, render_risk_badge
from core.formatters import format_price
from core.api_client import get_pairs_from_api


def init_watchlist():
    if "watchlist" not in st.session_state:
        st.session_state["watchlist"] = []


def add_to_watchlist(raw_symbol: str):
    init_watchlist()
    if raw_symbol not in st.session_state["watchlist"]:
        st.session_state["watchlist"].append(raw_symbol)
        return True
    return False


def render():
    render_hero("📊 Рекомендовані пари", "Живі торгові пари з базовою оцінкою ризику для новачка.")

    init_watchlist()

    col1, col2 = st.columns(2)
    with col1:
        beginner_only = st.checkbox("Показувати лише пари для новачків", value=True)
    with col2:
        limit = st.slider("Скільки пар показати", min_value=5, max_value=20, value=10)

    try:
        pairs = get_pairs_from_api(beginner_only=beginner_only, limit=limit)
    except Exception as e:
        st.error(f"Не вдалося завантажити дані з API: {e}")
        st.info("Переконайся, що FastAPI backend запущений на http://127.0.0.1:8000")
        return

    if not pairs:
        st.warning("Пари не знайдено.")
        return

    rows = []
    for pair in pairs:
        rows.append({
            "Пара": pair["symbol"],
            "Ціна": format_price(pair["price"]),
            "24г зміна %": pair["change_24h"],
            "Обсяг": pair["volume_level"],
            "Волатильність": pair["volatility_level"],
            "Ризик": f"{pair['risk_score']}% ({get_risk_label(pair['risk_score'])})",
            "Для новачка": "Так" if pair["beginner_friendly"] else "Ні"
        })

    df = pd.DataFrame(rows)
    st.dataframe(df, use_container_width=True)

    st.markdown("### Детальніше по парах")
    for pair in pairs:
        st.markdown(f"#### {pair['symbol']}")
        st.write(f"Ціна зараз: **{format_price(pair['price'])}**")
        st.write(f"Зміна за 24 години: **{pair['change_24h']}%**")
        render_risk_badge(get_risk_label(pair["risk_score"]))
        st.write(pair["why"])

        c1, c2 = st.columns([1, 4])
        with c1:
            if st.button("⭐ В watchlist", key=f"pair_watch_{pair['raw_symbol']}"):
                added = add_to_watchlist(pair["raw_symbol"])
                if added:
                    st.success(f"{pair['raw_symbol']} додано в watchlist")
                else:
                    st.info("Ця пара вже є у watchlist")

        st.divider()