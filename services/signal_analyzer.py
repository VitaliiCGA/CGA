from services.market_data import get_klines_df
from services.indicators import enrich_indicators


def detect_trend(last_close: float, ema20: float, ema50: float) -> str:
    if last_close > ema20 > ema50:
        return "Висхідний"
    if last_close < ema20 < ema50:
        return "Низхідний"
    return "Нейтральний"


def detect_signal_action(rsi: float, trend: str, price: float, ema20: float) -> str:
    if trend == "Висхідний" and rsi < 35 and price >= ema20:
        return "Обережний вхід можливий"
    if trend == "Низхідний" and rsi > 65:
        return "Для новачка краще не входити"
    if 40 <= rsi <= 60 and trend == "Нейтральний":
        return "Краще спостерігати"
    if rsi >= 70:
        return "Ризик перегрітого входу"
    if rsi <= 30:
        return "Можливий технічний відскок, але потрібне підтвердження"

    return "Потрібно зачекати"


def estimate_signal_risk(rsi: float, trend: str) -> int:
    risk = 35

    if trend == "Низхідний":
        risk += 20
    elif trend == "Нейтральний":
        risk += 10

    if rsi >= 70 or rsi <= 30:
        risk += 15

    return max(10, min(90, risk))


def build_explanation(symbol: str, trend: str, rsi: float, price: float, ema20: float, ema50: float, action: str) -> str:
    parts = [f"Пара {symbol} зараз виглядає так: тренд — {trend.lower()}."]

    if rsi < 30:
        parts.append("RSI показує сильну перепроданість. Це означає, що ціна падала досить активно.")
    elif rsi < 40:
        parts.append("RSI нижче середини, тобто ринок виглядає слабким, але ще не критичним.")
    elif rsi <= 60:
        parts.append("RSI в нейтральній зоні. Яскравої переваги в покупців або продавців не видно.")
    elif rsi < 70:
        parts.append("RSI підвищений, отже покупці були активнішими останнім часом.")
    else:
        parts.append("RSI вже високий. Це може означати перегрітий рух і підвищений ризик пізнього входу.")

    if price > ema20 and price > ema50:
        parts.append("Ціна тримається вище EMA 20 і EMA 50, це підтримує позитивний сценарій.")
    elif price < ema20 and price < ema50:
        parts.append("Ціна нижче EMA 20 та EMA 50, тобто ринок зараз слабший.")
    else:
        parts.append("Ціна знаходиться між середніми, тому картина поки неоднозначна.")

    parts.append(f"Поточний навчальний висновок CGA: {action.lower()}.")
    return " ".join(parts)


def build_beginner_advice(risk_score: int, trend: str, rsi: float, action: str):
    if risk_score >= 70:
        level = "Небажано для новачка"
        do_now = "Краще не входити в угоду. Спостерігай і вчися читати ринок."
        avoid = [
            "Не заходь на емоціях",
            "Не використовуй весь бюджет",
            "Не лізь у ф'ючерси з плечем"
        ]
    elif risk_score >= 50:
        level = "Обережно"
        do_now = "Можна спостерігати або заходити лише дуже малою сумою, якщо є чіткий план."
        avoid = [
            "Не поспішай відкривати угоду без причини",
            "Не збільшуй суму через страх пропустити рух",
            "Не відкривай одразу кілька схожих позицій"
        ]
    else:
        level = "Відносно спокійно"
        do_now = "Ситуація виглядає спокійнішою, але все одно потрібен план і обмеження ризику."
        avoid = [
            "Не сприймай це як гарантію успіху",
            "Не забувай про стоп-логіку",
            "Не вкладай весь бюджет в одну ідею"
        ]

    budget_tip = "Для новачка краще ризикувати лише малою частиною бюджету: приблизно 2–5% на одну ідею."

    if rsi >= 70:
        extra = "Ринок може бути перегрітим. Купувати після сильного росту часто психологічно привабливо, але це ризиковано."
    elif rsi <= 30:
        extra = "Ринок виглядає перепроданим. Іноді це дає відскок, але падіння може продовжитися."
    elif trend == "Нейтральний":
        extra = "Чіткого напрямку немає. Для новачка це часто означає: краще не поспішати."
    else:
        extra = f"Поточний висновок системи: {action.lower()}."

    return {
        "level": level,
        "do_now": do_now,
        "avoid": avoid,
        "budget_tip": budget_tip,
        "extra": extra,
    }


def analyze_symbol(symbol: str, interval: str = "1h", limit: int = 200):
    df = get_klines_df(symbol=symbol, interval=interval, limit=limit)
    df = enrich_indicators(df)

    last = df.iloc[-1]

    price = float(last["close"])
    ema20 = float(last["ema_20"])
    ema50 = float(last["ema_50"])
    rsi = float(last["rsi_14"])

    trend = detect_trend(price, ema20, ema50)
    action = detect_signal_action(rsi, trend, price, ema20)
    explanation = build_explanation(symbol, trend, rsi, price, ema20, ema50, action)
    risk_score = estimate_signal_risk(rsi, trend)
    beginner = build_beginner_advice(risk_score, trend, rsi, action)

    recent_change_pct = ((df["close"].iloc[-1] - df["close"].iloc[-10]) / df["close"].iloc[-10]) * 100 if len(df) >= 10 else 0

    chart_df = df[["open_time", "close", "ema_20", "ema_50", "rsi_14"]].copy()
    chart_df = chart_df.rename(
        columns={
            "open_time": "time",
            "close": "price",
            "ema_20": "ema20",
            "ema_50": "ema50",
            "rsi_14": "rsi",
        }
    )
    chart_df = chart_df.set_index("time")

    return {
        "symbol": symbol,
        "interval": interval,
        "price": round(price, 6),
        "ema20": round(ema20, 6),
        "ema50": round(ema50, 6),
        "rsi": round(rsi, 2),
        "trend": trend,
        "action": action,
        "risk_score": round(risk_score),
        "recent_change_pct": round(recent_change_pct, 2),
        "explanation": explanation,
        "chart_df": chart_df,
        "beginner": beginner,
    }