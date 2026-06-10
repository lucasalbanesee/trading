"""
Stationarity and cointegration tests.
All functions return a dict so callers can unpack what they need.
"""
import numpy as np
import pandas as pd
from statsmodels.tsa.stattools import adfuller, kpss, coint
from statsmodels.tsa.vector_ar.vecm import coint_johansen


def adf_test(series: pd.Series, max_lags: int = None) -> dict:
    """Augmented Dickey-Fuller. H0: unit root (non-stationary)."""
    result = adfuller(series.dropna(), maxlag=max_lags, autolag="AIC")
    return {
        "stat": result[0],
        "pvalue": result[1],
        "lags_used": result[2],
        "nobs": result[3],
        "critical_values": result[4],
        "stationary_5pct": result[1] < 0.05,
    }


def kpss_test(series: pd.Series, regression: str = "c") -> dict:
    """KPSS test. H0: stationary. Use alongside ADF."""
    stat, pvalue, lags, crit = kpss(series.dropna(), regression=regression, nlags="auto")
    return {
        "stat": stat,
        "pvalue": pvalue,
        "lags_used": lags,
        "critical_values": crit,
        "stationary_5pct": pvalue > 0.05,
    }


def engle_granger(y: pd.Series, x: pd.Series) -> dict:
    """Engle-Granger two-step cointegration test."""
    t_stat, pvalue, crit = coint(y.dropna(), x.dropna())
    return {
        "stat": t_stat,
        "pvalue": pvalue,
        "critical_values": crit,
        "cointegrated_5pct": pvalue < 0.05,
    }


def johansen_test(df: pd.DataFrame, det_order: int = 0, k_ar_diff: int = 1) -> dict:
    """
    Johansen cointegration test on a DataFrame of price series.
    Returns trace stats and critical values for rank 0,1,...
    """
    result = coint_johansen(df.dropna(), det_order=det_order, k_ar_diff=k_ar_diff)
    return {
        "trace_stat": result.lr1,
        "trace_crit_90": result.cvt[:, 0],
        "trace_crit_95": result.cvt[:, 1],
        "trace_crit_99": result.cvt[:, 2],
        "max_eig_stat": result.lr2,
        "eigenvectors": result.evec,
        "rank_at_95": int(np.sum(result.lr1 > result.cvt[:, 1])),
    }


def half_life(spread: pd.Series) -> float:
    """
    Estimate mean reversion half-life via AR(1) regression on spread.
    ΔS_t = α + β·S_{t-1} + ε  →  HL = -ln(2) / ln(1 + β)
    Returns half-life in same units as the input index (bars).
    """
    spread = spread.dropna()
    delta = spread.diff().dropna()
    lag = spread.shift(1).dropna()
    lag, delta = lag.align(delta, join="inner")
    beta = np.polyfit(lag, delta, 1)[0]
    if beta >= 0:
        return np.inf  # no mean reversion
    return -np.log(2) / np.log(1 + beta)
