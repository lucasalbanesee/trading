"""
Hurst exponent estimation.
H < 0.5 → mean reverting
H = 0.5 → random walk
H > 0.5 → trending
"""
import numpy as np
import pandas as pd


def hurst_rs(series: pd.Series, min_window: int = 8) -> float:
    """
    Classical R/S (rescaled range) Hurst exponent.
    Fast and good enough for EDA; use hurst package for production.
    """
    series = series.dropna().values
    n = len(series)
    lags = [2 ** i for i in range(int(np.log2(min_window)), int(np.log2(n // 2)) + 1)]
    rs_values = []
    for lag in lags:
        chunks = [series[i : i + lag] for i in range(0, n - lag, lag)]
        rs_chunk = []
        for chunk in chunks:
            mean = chunk.mean()
            deviate = np.cumsum(chunk - mean)
            r = deviate.max() - deviate.min()
            s = chunk.std(ddof=1)
            if s > 0:
                rs_chunk.append(r / s)
        if rs_chunk:
            rs_values.append(np.mean(rs_chunk))
    if len(rs_values) < 2:
        return np.nan
    h, _ = np.polyfit(np.log(lags[: len(rs_values)]), np.log(rs_values), 1)
    return h


def variance_ratio(series: pd.Series, lags: list[int] = [2, 4, 8, 16]) -> dict:
    """
    Variance ratio test at multiple lags.
    VR < 1 → mean reverting at that horizon.
    """
    returns = series.pct_change().dropna()
    var_1 = returns.var()
    results = {}
    for lag in lags:
        var_k = returns.rolling(lag).sum().var() / lag
        results[lag] = var_k / var_1 if var_1 > 0 else np.nan
    return results
