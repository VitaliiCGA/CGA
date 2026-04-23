import streamlit as st


def apply_global_styles():
    st.markdown(
        """
        <style>
        .main {
            padding-top: 1rem;
        }

        .block-container {
            padding-top: 1.5rem;
            padding-bottom: 2rem;
            max-width: 1100px;
        }

        h1, h2, h3 {
            letter-spacing: -0.02em;
        }

        .cga-hero {
            padding: 22px 24px;
            border-radius: 18px;
            background: linear-gradient(135deg, #0f172a 0%, #1e293b 100%);
            color: white;
            margin-bottom: 18px;
            box-shadow: 0 10px 30px rgba(15, 23, 42, 0.18);
        }

        .cga-hero h1 {
            margin: 0 0 8px 0;
            font-size: 2rem;
        }

        .cga-hero p {
            margin: 0;
            opacity: 0.92;
            font-size: 1rem;
        }

        .cga-card {
            background: #ffffff;
            padding: 18px;
            border-radius: 16px;
            border: 1px solid rgba(15, 23, 42, 0.08);
            box-shadow: 0 6px 20px rgba(15, 23, 42, 0.06);
            margin-bottom: 14px;
        }

        .cga-card-title {
            font-size: 1.05rem;
            font-weight: 700;
            margin-bottom: 8px;
            color: #0f172a;
        }

        .cga-card-text {
            color: #334155;
            line-height: 1.5;
            font-size: 0.96rem;
        }

        .risk-low {
            padding: 10px 14px;
            border-radius: 12px;
            background: rgba(34, 197, 94, 0.12);
            color: #166534;
            font-weight: 600;
            display: inline-block;
        }

        .risk-medium {
            padding: 10px 14px;
            border-radius: 12px;
            background: rgba(245, 158, 11, 0.15);
            color: #92400e;
            font-weight: 600;
            display: inline-block;
        }

        .risk-high {
            padding: 10px 14px;
            border-radius: 12px;
            background: rgba(239, 68, 68, 0.12);
            color: #991b1b;
            font-weight: 600;
            display: inline-block;
        }

        .mini-note {
            font-size: 0.9rem;
            color: #475569;
            margin-top: 6px;
        }

        section[data-testid="stSidebar"] {
            border-right: 1px solid rgba(15, 23, 42, 0.08);
        }

        section[data-testid="stSidebar"] .stRadio label {
            font-size: 0.96rem;
        }

        div[data-testid="stMetric"] {
            background: white;
            border: 1px solid rgba(15, 23, 42, 0.08);
            border-radius: 16px;
            padding: 10px;
            box-shadow: 0 6px 20px rgba(15, 23, 42, 0.05);
        }
        </style>
        """,
        unsafe_allow_html=True,
    )


def render_hero(title: str, subtitle: str):
    st.markdown(
        f"""
        <div class="cga-hero">
            <h1>{title}</h1>
            <p>{subtitle}</p>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_card(title: str, text: str):
    st.markdown(
        f"""
        <div class="cga-card">
            <div class="cga-card-title">{title}</div>
            <div class="cga-card-text">{text}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_risk_badge(label: str):
    css_class = "risk-medium"

    if label.lower() == "низький":
        css_class = "risk-low"
    elif label.lower() == "високий":
        css_class = "risk-high"

    st.markdown(
        f'<div class="{css_class}">Ризик: {label}</div>',
        unsafe_allow_html=True,
    )