import streamlit as st
from services.signal_analyzer import analyze_symbol
from services.pair_selector import get_pairs, get_risk_label
from utils.ui import render_hero, render_risk_badge
from core.formatters import format_price
from core.constants import SUPPORTED_INTERVALS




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
    render_hero(
        "🧠 Аналіз сигналу",
        "Просте пояснення ринку для новачка: що відбувається і що краще робити обережно."
    )

    init_watchlist()

    try:
        pairs = get_pairs(beginner_only=False, limit=30)
        available_symbols = [p["raw_symbol"] for p in pairs]
    except Exception as e:
        st.error(f"Не вдалося завантажити список пар: {e}")
        return

    default_symbol = available_symbols[0]

    if "selected_symbol_for_analysis" in st.session_state:
        saved_symbol = st.session_state["selected_symbol_for_analysis"]
        if saved_symbol in available_symbols:
            default_symbol = saved_symbol

    default_index = available_symbols.index(default_symbol)

    col1, col2 = st.columns(2)

    with col1:
        symbol = st.selectbox(
            "Оберіть пару",
            available_symbols,
            index=default_index
        )

    with col2:
        interval = st.selectbox("Інтервал", SUPPORTED_INTERVALS, index=1)

    top1, top2 = st.columns([1, 1])

    with top1:
        if st.button("Проаналізувати"):
            try:
                result = analyze_symbol(symbol=symbol, interval=interval, limit=200)
                st.session_state["last_analysis"] = result
                st.session_state["selected_symbol_for_analysis"] = symbol
            except Exception as e:
                st.error(f"Не вдалося виконати аналіз: {e}")
                return

    with top2:
        if st.button("⭐ Додати в watchlist"):
            added = add_to_watchlist(symbol)
            if added:
                st.success(f"{symbol} додано в watchlist")
            else:
                st.info("Ця пара вже є у watchlist")

    auto_run = st.session_state.get("go_to_analysis", False)

    if auto_run:
        try:
            result = analyze_symbol(symbol=symbol, interval=interval, limit=200)
            st.session_state["last_analysis"] = result
            st.session_state["go_to_analysis"] = False
        except Exception as e:
            st.error(f"Не вдалося виконати аналіз: {e}")
            return

    result = st.session_state.get("last_analysis")

    if not result:
        st.info("Обери пару та натисни 'Проаналізувати'.")
        return

    st.markdown(f"## {result['symbol']}")

    m1, m2, m3 = st.columns(3)
    with m1:
        st.metric("Поточна ціна", format_price(result["price"]))
    with m2:
        st.metric("RSI", result["rsi"])
    with m3:
        st.metric("Зміна", f"{result['recent_change_pct']}%")

    st.write(f"EMA 20: **{format_price(result['ema20'])}**")
    st.write(f"EMA 50: **{format_price(result['ema50'])}**")
    st.write(f"Тренд: **{result['trend']}**")
    st.write(f"Навчальна дія: **{result['action']}**")
    render_risk_badge(get_risk_label(result["risk_score"]))

    st.markdown("### Графік ціни та EMA")
    st.line_chart(result["chart_df"][["price", "ema20", "ema50"]], use_container_width=True)

    st.markdown("### Графік RSI")
    st.line_chart(result["chart_df"][["rsi"]], use_container_width=True)

    st.markdown("### Просте пояснення")
    st.info(result["explanation"])

    st.markdown("### Режим новачка")
    beginner = result["beginner"]

    if beginner["level"] == "Небажано для новачка":
        st.error(f"Статус: {beginner['level']}")
    elif beginner["level"] == "Обережно":
        st.warning(f"Статус: {beginner['level']}")
    else:
        st.success(f"Статус: {beginner['level']}")

    st.write(f"**Що робити зараз:** {beginner['do_now']}")
    st.write(f"**Порада по бюджету:** {beginner['budget_tip']}")
    st.write(f"**Додатково:** {beginner['extra']}")

    st.markdown("### Чого краще не робити")
    for item in beginner["avoid"]:
        st.write(f"- {item}")