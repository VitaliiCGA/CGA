import pandas as pd


def calculate_ema(series: pd.Series, period: int) -> pd.Series:
    return series.ewm(span=period, adjust=False).mean()


def calculate_rsi(series: pd.Series, period: int = 14) -> pd.Series:
    delta = series.diff()

    gain = delta.clip(lower=0)
    loss = -delta.clip(upper=0)

    avg_gain = gain.ewm(alpha=1 / period, min_periods=period, adjust=False).mean()
    avg_loss = loss.ewm(alpha=1 / period, min_periods=period, adjust=False).mean()

    rs = avg_gain / avg_loss
    rsi = 100 - (100 / (1 + rs))
    return rsi


def enrich_indicators(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()

    df["ema_20"] = calculate_ema(df["close"], 20)
    df["ema_50"] = calculate_ema(df["close"], 50)
    df["rsi_14"] = calculate_rsi(df["close"], 14)

    return df