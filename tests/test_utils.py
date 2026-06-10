import numpy as np
import pandas as pd
from utils.statistics import half_life, ou_zscore

def make_ou(n=500, kappa=0.2, seed=42):
    rng = np.random.default_rng(seed)
    x = np.zeros(n)
    for t in range(1, n): x[t] = x[t-1] + kappa*(0 - x[t-1]) + 0.01*rng.normal()
    return pd.Series(x)

def test_half_life_reasonable():
    hl = half_life(make_ou())
    assert 2 < hl < 15, f"got {hl}"

def test_zscore_normalized():
    z = ou_zscore(make_ou())
    assert abs(z.mean()) < 0.1
    assert abs(z.std() - 1) < 0.1
