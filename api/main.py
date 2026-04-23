from fastapi import FastAPI, Query
from fastapi.middleware.cors import CORSMiddleware

from services.pair_selector import get_pairs
from services.market_overview import build_market_overview
from services.signal_analyzer import analyze_symbol
from core.constants import SUPPORTED_INTERVALS

app = FastAPI(
    title="CGA API",
    description="Backend API for Crypto Guide AI",
    version="0.1.0",
)

# Поки що відкрито для локальної розробки
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/health")
def health():
    return {
        "status": "ok",
        "service": "CGA API",
        "version": "0.1.0",
    }


@app.get("/pairs")
def pairs(
    beginner_only: bool = Query(default=False),
    limit: int = Query(default=10, ge=1, le=50),
):
    data = get_pairs(beginner_only=beginner_only, limit=limit)
    return {
        "count": len(data),
        "items": data,
    }


@app.get("/market-overview")
def market_overview():
    return build_market_overview()


@app.get("/signal-analysis")
def signal_analysis(
    symbol: str = Query(..., description="Наприклад BTCUSDT"),
    interval: str = Query(default="1h"),
):
    if interval not in SUPPORTED_INTERVALS:
        return {
            "error": f"Unsupported interval. Allowed: {SUPPORTED_INTERVALS}"
        }

    result = analyze_symbol(symbol=symbol, interval=interval, limit=200)

    # chart_df не дуже зручний у сирому DataFrame вигляді для API
    chart_rows = []
    chart_df = result["chart_df"].reset_index()

    for _, row in chart_df.iterrows():
        chart_rows.append({
            "time": str(row["time"]),
            "price": float(row["price"]),
            "ema20": float(row["ema20"]),
            "ema50": float(row["ema50"]),
            "rsi": float(row["rsi"]),
        })

    api_result = {
        "symbol": result["symbol"],
        "interval": result["interval"],
        "price": result["price"],
        "ema20": result["ema20"],
        "ema50": result["ema50"],
        "rsi": result["rsi"],
        "trend": result["trend"],
        "action": result["action"],
        "risk_score": result["risk_score"],
        "recent_change_pct": result["recent_change_pct"],
        "explanation": result["explanation"],
        "beginner": result["beginner"],
        "chart": chart_rows,
    }

    return api_result