import requests
import pandas as pd

# Для публічних ринкових даних Binance рекомендує саме цей endpoint
BASE_URL = "https://data-api.binance.vision"


def fetch_24h_tickers():
    url = f"{BASE_URL}/api/v3/ticker/24hr"
    response = requests.get(url, timeout=10)
    response.raise_for_status()
    return response.json()


def get_usdt_spot_pairs():
    data = fetch_24h_tickers()

    pairs = []
    for item in data:
        symbol = item.get("symbol", "")

        if not symbol.endswith("USDT"):
            continue

        try:
            last_price = float(item["lastPrice"])
            price_change_pct = float(item["priceChangePercent"])
            quote_volume = float(item["quoteVolume"])
            count = int(item["count"])
        except (KeyError, ValueError, TypeError):
            continue

        if last_price <= 0:
            continue

        pairs.append({
            "symbol": symbol,
            "price": last_price,
            "change_24h": price_change_pct,
            "quote_volume": quote_volume,
            "trade_count": count,
        })

    return pairs


def fetch_klines(symbol: str, interval: str = "1h", limit: int = 200):
    url = f"{BASE_URL}/api/v3/klines"
    params = {
        "symbol": symbol,
        "interval": interval,
        "limit": limit
    }

    response = requests.get(url, params=params, timeout=10)
    response.raise_for_status()
    return response.json()


def get_klines_df(symbol: str, interval: str = "1h", limit: int = 200) -> pd.DataFrame:
    raw = fetch_klines(symbol=symbol, interval=interval, limit=limit)

    columns = [
        "open_time",
        "open",
        "high",
        "low",
        "close",
        "volume",
        "close_time",
        "quote_asset_volume",
        "number_of_trades",
        "taker_buy_base_volume",
        "taker_buy_quote_volume",
        "ignore",
    ]

    df = pd.DataFrame(raw, columns=columns)

    numeric_cols = [
        "open", "high", "low", "close", "volume",
        "quote_asset_volume", "taker_buy_base_volume", "taker_buy_quote_volume"
    ]

    for col in numeric_cols:
        df[col] = pd.to_numeric(df[col], errors="coerce")

    df["number_of_trades"] = pd.to_numeric(df["number_of_trades"], errors="coerce")
    df["open_time"] = pd.to_datetime(df["open_time"], unit="ms")
    df["close_time"] = pd.to_datetime(df["close_time"], unit="ms")

    return df