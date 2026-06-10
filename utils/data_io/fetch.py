"""
Data fetching layer. Thin wrapper around yfinance with local caching.
"""
import os
import pandas as pd
import yfinance as yf
from pathlib import Path

CACHE_DIR = Path(__file__).resolve().parents[3] / "data" / "cache"
CACHE_DIR.mkdir(parents=True, exist_ok=True)


def fetch_ohlcv(
    ticker: str,
    start: str,
    end: str,
    interval: str = "1d",
    force_download: bool = False,
) -> pd.DataFrame:
    """
    Fetch OHLCV data. Caches to parquet to avoid repeated API calls.

    ticker   : yfinance ticker, e.g. "EURGBP=X", "AUDUSD=X"
    interval : "1m","5m","1h","1d","1wk"
    """
    cache_file = CACHE_DIR / f"{ticker.replace('/', '_')}_{interval}_{start}_{end}.parquet"
    if cache_file.exists() and not force_download:
        return pd.read_parquet(cache_file)

    df = yf.download(ticker, start=start, end=end, interval=interval, auto_adjust=True, progress=False)
    if df.empty:
        raise ValueError(f"No data returned for {ticker}")
    df.to_parquet(cache_file)
    return df


def fetch_pair(
    base: str,
    quote: str,
    start: str,
    end: str,
    interval: str = "1d",
) -> pd.Series:
    """
    Convenience wrapper — returns Close series for a forex pair.
    e.g. fetch_pair("EUR", "GBP", "2020-01-01", "2024-01-01")
    """
    ticker = f"{base}{quote}=X"
    df = fetch_ohlcv(ticker, start=start, end=end, interval=interval)
    return df["Close"].rename(f"{base}/{quote}")
