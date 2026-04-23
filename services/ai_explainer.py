import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))


def build_ai_prompt(
    symbol: str,
    interval: str,
    price: float,
    trend: str,
    rsi: float,
    ema20: float,
    ema50: float,
    risk_score: int,
    action: str,
    recent_change_pct: float,
) -> str:
    return f"""
Ти AI-помічник у застосунку CGA (Crypto Guide AI).
Пояснюй українською мовою.
Пиши дуже просто, ніби для новачка.
Не обіцяй прибуток.
Не давай категоричних фінансових порад.
Не використовуй складний жаргон без пояснення.
У кінці обов'язково додай коротке попередження про ризик.

Дані:
- Пара: {symbol}
- Інтервал: {interval}
- Поточна ціна: {price}
- Тренд: {trend}
- RSI: {rsi}
- EMA 20: {ema20}
- EMA 50: {ema50}
- Оцінка ризику: {risk_score}%
- Навчальна дія CGA: {action}
- Нещодавня зміна ціни: {recent_change_pct}%

Потрібно дати відповідь у такій структурі:
1. Що зараз відбувається
2. Що це означає для новачка
3. Що робити обережно
4. Чого краще не робити
5. Коротке попередження про ризик

Пиши коротко, зрозуміло і по суті.
""".strip()


def get_ai_explanation(
    symbol,
    interval,
    price,
    trend,
    rsi,
    ema20,
    ema50,
    risk_score,
    action,
    recent_change_pct,
):
    import os

    if not os.getenv("OPENAI_API_KEY"):
        return "⚠️ AI недоступний: не заданий API ключ"

    try:
        prompt = build_ai_prompt(
            symbol,
            interval,
            price,
            trend,
            rsi,
            ema20,
            ema50,
            risk_score,
            action,
            recent_change_pct,
        )

        response = client.responses.create(
            model="gpt-4o-mini",
            input=prompt,
            temperature=0.4,
            max_output_tokens=400,
        )

        return response.output_text.strip()

    except Exception as e:
        return f"""
🤖 AI тимчасово недоступний.

Причина:
{str(e)}

💡 Це не проблема коду.
Швидше за все:
- немає коштів на API
- або перевищений ліміт

👉 Але CGA продовжує працювати з базовою логікою.
"""