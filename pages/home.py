import streamlit as st
from config import APP_NAME, APP_TAGLINE, DISCLAIMER
from utils.ui import render_hero, render_card, render_risk_badge
from services.market_overview import build_market_overview


def render():
    render_hero(APP_NAME, APP_TAGLINE)

    st.write(
        """
        **CGA** допомагає новачкам зрозуміти крипторинок простою мовою:
        без хаосу, без складних формулювань і без імпульсивного підходу.
        """
    )

    st.markdown("## Сьогоднішній короткий огляд ринку")

    try:
        overview = build_market_overview()

        col1, col2, col3 = st.columns(3)
        with col1:
            st.metric("Низький ризик", overview["counts"]["low_risk"])
        with col2:
            st.metric("Середній ризик", overview["counts"]["medium_risk"])
        with col3:
            st.metric("Високий ризик", overview["counts"]["high_risk"])

        st.markdown(f"### Стан ринку: **{overview['market_status']}**")
        st.write(overview["market_note"])
        st.info(overview["beginner_message"])

        col_a, col_b = st.columns(2)

        with col_a:
            st.markdown("### Парами, які виглядають спокійніше")
            if overview["safe_pairs"]:
                for pair in overview["safe_pairs"]:
                    st.markdown(f"**{pair['symbol']}**")
                    render_risk_badge("Низький" if pair["risk_score"] <= 30 else "Середній")
                    st.write(pair["why"])
                    st.caption(f"24г зміна: {pair['change_24h']}%")
                    st.divider()
            else:
                st.write("Зараз немає очевидно спокійних варіантів.")

        with col_b:
            st.markdown("### Пари з підвищеним ризиком")
            if overview["risky_pairs"]:
                for pair in overview["risky_pairs"]:
                    st.markdown(f"**{pair['symbol']}**")
                    render_risk_badge("Високий")
                    st.write(pair["why"])
                    st.caption(f"24г зміна: {pair['change_24h']}%")
                    st.divider()
            else:
                st.write("Зараз немає явних перегрітих пар.")

    except Exception as e:
        st.warning(f"Не вдалося побудувати огляд ринку: {e}")

    st.markdown("## Що є в CGA")

    col1, col2 = st.columns(2)

    with col1:
        render_card(
            "📖 Словник трейдера",
            "Прості пояснення термінів: лонг, шорт, стоп-лосс, ф’ючерси, плече та інше."
        )
        render_card(
            "📊 Рекомендовані пари",
            "Живі ринкові дані, базова оцінка ризику і відбір пар, які більше підходять новачкам."
        )
        render_card(
            "🧠 Аналіз сигналу",
            "Пояснення того, що зараз відбувається з парою: тренд, RSI, EMA та проста дія для новачка."
        )

    with col2:
        render_card(
            "🎓 Навчальні сценарії",
            "Типові ринкові ситуації: перегрітий ринок, перепроданість, нейтральна фаза, висхідний і низхідний тренд."
        )
        render_card(
            "🗺️ План дії для новачка",
            "Покрокова логіка навчання: від термінів до перших обережних дій маленькими сумами."
        )
        render_card(
            "💰 Калькулятор бюджету",
            "Орієнтовна підказка, яку частину бюджету краще виділяти на одну ідею."
        )

    st.warning(DISCLAIMER)