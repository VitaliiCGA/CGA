from config import RISK_PROFILES

def calculate_budget_plan(budget: float, profile: str):
    settings = RISK_PROFILES[profile]

    position_min = round(budget * settings["position_min_pct"] / 100, 2)
    position_max = round(budget * settings["position_max_pct"] / 100, 2)
    risk_per_trade = round(budget * settings["risk_per_trade_pct"] / 100, 2)

    if profile == "Обережний":
        advice = "Починай з малих сум і не поспішай до складних інструментів."
        avoid = [
            "Не вкладати весь бюджет в одну угоду",
            "Не відкривати багато позицій одночасно",
            "Не заходити в надто волатильні пари без плану"
        ]
    elif profile == "Помірний":
        advice = "Можна брати трохи більші позиції, але лише з чітким планом."
        avoid = [
            "Не гнатися за різкими рухами ціни",
            "Не торгувати без логіки виходу",
            "Не збільшувати позицію через емоції"
        ]
    else:
        advice = "Агресивний стиль означає вищий шанс збитків."
        avoid = [
            "Не використовувати весь бюджет навіть при впевненості",
            "Не входити без плану виходу",
            "Не торгувати імпульсивно"
        ]

    return {
        "position_min": position_min,
        "position_max": position_max,
        "risk_per_trade": risk_per_trade,
        "advice": advice,
        "avoid": avoid
    }