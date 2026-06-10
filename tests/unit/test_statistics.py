"""Unit tests for statistics utilities."""
import numpy as np
import pandas as pd
import pytest
from utils.statistics.ou_process import fit_ou_ols, ou_zscore
from utils.statistics.stationarity import adf_test
from utils.statistics.hurst import hurst_rs


def make_ou_series(n=500, kappa=0.1, mu=0.0, sigma=0.02, seed=42):
    rng = np.random.default_rng(seed)
    x = np.zeros(n)
    for t in range(1, n):
        x[t] = x[t-1] + kappa * (mu - x[t-1]) + sigma * rng.normal()
    return pd.Series(x)


def test_half_life_reasonable():
    s = make_ou_series(kappa=0.1)
    params = fit_ou_ols(s)
    # True HL = ln(2)/0.1 ≈ 6.9 bars
    assert 3 < params["half_life"] < 20, f"half_life={params['half_life']}"


def test_adf_rejects_ou():
    s = make_ou_series(kappa=0.3, n=1000)
    result = adf_test(s)
    assert result["stationary_5pct"], "ADF should reject unit root for fast-reverting OU"


def test_hurst_below_half_for_mr():
    s = make_ou_series(kappa=0.2, n=2000)
    h = hurst_rs(s)
    assert h < 0.5, f"Hurst should be <0.5 for mean-reverting series, got {h:.3f}"
