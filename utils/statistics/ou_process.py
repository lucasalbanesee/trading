"""
Ornstein-Uhlenbeck process parameter estimation.
dX_t = κ(μ - X_t)dt + σ dW_t
"""
import numpy as np
import pandas as pd
from scipy.optimize import minimize


def fit_ou_ols(spread: pd.Series) -> dict:
    """
    OLS estimation of OU parameters via AR(1) regression.
    Fast approximation; use MLE for production.
    """
    spread = spread.dropna()
    dt = 1.0  # assume unit time steps (1 bar)
    delta = spread.diff().dropna()
    lag = spread.shift(1).dropna()
    lag, delta = lag.align(delta, join="inner")

    # OLS: ΔX = a + b·X_{t-1}
    X = np.column_stack([np.ones(len(lag)), lag])
    coeffs, residuals, _, _ = np.linalg.lstsq(X, delta, rcond=None)
    a, b = coeffs

    kappa = -b / dt
    mu = a / (kappa * dt) if kappa > 0 else np.nan
    sigma = delta.std() * np.sqrt(2 * kappa / (1 - np.exp(-2 * kappa * dt))) if kappa > 0 else np.nan
    hl = np.log(2) / kappa if kappa > 0 else np.inf

    return {
        "kappa": kappa,       # speed of mean reversion
        "mu": mu,             # long-run mean
        "sigma": sigma,       # volatility of spread
        "half_life": hl,      # bars
        "a": a,
        "b": b,
    }


def ou_zscore(spread: pd.Series, window: int = None) -> pd.Series:
    """
    Compute rolling z-score of spread.
    If window=None, use full-sample mean and std (static).
    """
    if window:
        mu = spread.rolling(window).mean()
        sigma = spread.rolling(window).std()
    else:
        mu = spread.mean()
        sigma = spread.std()
    return (spread - mu) / sigma
