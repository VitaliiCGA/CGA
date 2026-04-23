APP_NAME = "CGA — Crypto Guide AI"
APP_TAGLINE = "Простий помічник для новачків у криптотрейдингу"

DISCLAIMER = """
CGA не є фінансовою порадою.
Це навчальний застосунок, який допомагає зрозуміти базові терміни, ризики та логіку дій.
Будь-які рішення з реальними коштами користувач приймає самостійно.
"""

DEFAULT_PAIRS = [
    {
        "symbol": "BTC/USDT",
        "price": 68000,
        "change_24h": 1.8,
        "volume_level": "Високий",
        "volatility_level": "Середня",
        "risk_score": 28,
        "beginner_friendly": True,
        "why": "Найліквідніша і найзрозуміліша пара для стартового навчання."
    },
    {
        "symbol": "ETH/USDT",
        "price": 3400,
        "change_24h": 2.4,
        "volume_level": "Високий",
        "volatility_level": "Середня",
        "risk_score": 35,
        "beginner_friendly": True,
        "why": "Популярна пара з хорошою ліквідністю і відносно зрозумілими рухами."
    },
    {
        "symbol": "BNB/USDT",
        "price": 590,
        "change_24h": -0.9,
        "volume_level": "Середній",
        "volatility_level": "Середня",
        "risk_score": 42,
        "beginner_friendly": True,
        "why": "Більш активна, але ще придатна для навчального аналізу."
    },
    {
        "symbol": "SOL/USDT",
        "price": 175,
        "change_24h": 4.7,
        "volume_level": "Високий",
        "volatility_level": "Висока",
        "risk_score": 63,
        "beginner_friendly": False,
        "why": "Більш волатильна пара з вищим ризиком для новачка."
    }
]

RISK_PROFILES = {
    "Обережний": {
        "position_min_pct": 2,
        "position_max_pct": 5,
        "risk_per_trade_pct": 1
    },
    "Помірний": {
        "position_min_pct": 5,
        "position_max_pct": 10,
        "risk_per_trade_pct": 2
    },
    "Агресивний": {
        "position_min_pct": 10,
        "position_max_pct": 15,
        "risk_per_trade_pct": 3
    }
}