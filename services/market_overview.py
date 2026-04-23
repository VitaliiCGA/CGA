from services.pair_selector import get_pairs


def build_market_overview():
    pairs = get_pairs(beginner_only=False, limit=40)

    if not pairs:
        return {
            "market_status": "Немає даних",
            "market_note": "Не вдалося отримати дані по ринку.",
            "safe_pairs": [],
            "risky_pairs": [],
            "beginner_message": "Спробуй оновити дані пізніше."
        }

    total = len(pairs)
    low_risk = [p for p in pairs if p["risk_score"] <= 30]
    medium_risk = [p for p in pairs if 31 <= p["risk_score"] <= 60]
    high_risk = [p for p in pairs if p["risk_score"] > 60]

    avg_change = sum(p["change_24h"] for p in pairs) / total

    if len(high_risk) > total * 0.45:
        market_status = "Ринок нервовий"
        market_note = "На ринку зараз багато різких рухів. Для новачка це означає, що краще діяти особливо обережно."
    elif len(low_risk) > total * 0.35:
        market_status = "Ринок відносно спокійний"
        market_note = "Є більше пар із помірним ризиком. Це не гарантія безпеки, але фон трохи спокійніший."
    else:
        market_status = "Змішаний ринок"
        market_note = "На ринку немає повної рівноваги: частина пар виглядає спокійніше, частина — різкіше."

    if avg_change > 2:
        market_note += " Загалом ринок сьогодні виглядає сильнішим."
    elif avg_change < -2:
        market_note += " Загалом ринок сьогодні виглядає слабшим."
    else:
        market_note += " Загальний рух ринку без явного перекосу."

    safe_pairs = sorted(
        [p for p in pairs if p["beginner_friendly"]],
        key=lambda x: (x["risk_score"], -x["quote_volume"])
    )[:3]

    risky_pairs = sorted(
        pairs,
        key=lambda x: (-x["risk_score"], -abs(x["change_24h"]))
    )[:3]

    if market_status == "Ринок нервовий":
        beginner_message = "Для новачка сьогодні краща стратегія — більше спостерігати, менше діяти."
    elif market_status == "Ринок відносно спокійний":
        beginner_message = "Можна вчитись на більш спокійних парах, але все одно без поспіху й великих сум."
    else:
        beginner_message = "Ситуація неоднорідна. Краще дивитися на конкретну пару, а не настрій ринку загалом."

    return {
        "market_status": market_status,
        "market_note": market_note,
        "safe_pairs": safe_pairs,
        "risky_pairs": risky_pairs,
        "beginner_message": beginner_message,
        "counts": {
            "low_risk": len(low_risk),
            "medium_risk": len(medium_risk),
            "high_risk": len(high_risk),
        }
    }