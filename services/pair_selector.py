from services.market_data import get_usdt_spot_pairs


def get_risk_label(risk_score):
    if risk_score <= 30:
        return "Низький"
    if risk_score <= 60:
        return "Середній"
    return "Високий"


def get_volume_label(quote_volume):
    if quote_volume >= 100_000_000:
        return "Високий"
    if quote_volume >= 20_000_000:
        return "Середній"
    return "Низький"


def get_volatility_label(change_24h):
    move = abs(change_24h)
    if move < 2:
        return "Низька"
    if move < 5:
        return "Середня"
    return "Висока"


def estimate_risk_score(change_24h, quote_volume, trade_count):
    risk = 0

    move = abs(change_24h)

    # Волатильність
    if move < 2:
        risk += 15
    elif move < 5:
        risk += 35
    else:
        risk += 60

    # Ліквідність: чим менший обсяг, тим вищий ризик
    if quote_volume >= 100_000_000:
        risk -= 15
    elif quote_volume >= 20_000_000:
        risk -= 5
    else:
        risk += 15

    # Активність торгів
    if trade_count >= 200_000:
        risk -= 10
    elif trade_count < 20_000:
        risk += 10

    risk = max(5, min(95, risk))
    return risk


def is_beginner_friendly(symbol, risk_score, quote_volume):
    majors = {"BTCUSDT", "ETHUSDT", "BNBUSDT", "SOLUSDT", "XRPUSDT"}

    if symbol in majors and risk_score <= 60:
        return True

    if risk_score <= 40 and quote_volume >= 50_000_000:
        return True

    return False


def build_pair_description(symbol, risk_score, change_24h, quote_volume):
    parts = []

    if symbol in {"BTCUSDT", "ETHUSDT"}:
        parts.append("Одна з найвідоміших і найліквідніших пар.")
    elif quote_volume >= 100_000_000:
        parts.append("Пара має високий торговий обсяг.")
    else:
        parts.append("Пара не з найстабільніших для старту.")

    move = abs(change_24h)
    if move < 2:
        parts.append("Рух за 24 години відносно спокійний.")
    elif move < 5:
        parts.append("Є помітний рух ціни, але без екстремальної волатильності.")
    else:
        parts.append("Рух ціни різкий, тому ризик для новачка вищий.")

    if risk_score <= 30:
        parts.append("Загалом виглядає відносно спокійно для навчального спостереження.")
    elif risk_score <= 60:
        parts.append("Потрібна обережність і чіткий план входу.")
    else:
        parts.append("Для новачка така пара може бути занадто нервовою.")

    return " ".join(parts)


def get_pairs(beginner_only=False, limit=12):
    raw_pairs = get_usdt_spot_pairs()
    result = []

    for pair in raw_pairs:
        symbol = pair["symbol"]
        risk_score = estimate_risk_score(
            change_24h=pair["change_24h"],
            quote_volume=pair["quote_volume"],
            trade_count=pair["trade_count"],
        )

        beginner_friendly = is_beginner_friendly(
            symbol=symbol,
            risk_score=risk_score,
            quote_volume=pair["quote_volume"],
        )

        item = {
            "symbol": f"{symbol[:-4]}/USDT",
            "raw_symbol": symbol,
            "price": pair["price"],
            "change_24h": round(pair["change_24h"], 2),
            "volume_level": get_volume_label(pair["quote_volume"]),
            "volatility_level": get_volatility_label(pair["change_24h"]),
            "risk_score": risk_score,
            "beginner_friendly": beginner_friendly,
            "quote_volume": pair["quote_volume"],
            "trade_count": pair["trade_count"],
            "why": build_pair_description(
                symbol=symbol,
                risk_score=risk_score,
                change_24h=pair["change_24h"],
                quote_volume=pair["quote_volume"],
            ),
        }

        result.append(item)

    # Спочатку дружні до новачка, потім нижчий ризик, потім більший обсяг
    result = sorted(
        result,
        key=lambda x: (
            not x["beginner_friendly"],
            x["risk_score"],
            -x["quote_volume"],
        )
    )

    if beginner_only:
        result = [p for p in result if p["beginner_friendly"]]

    return result[:limit]