"""
01 — FX Pair Scoring for Mean Reversion
========================================
Goal: score candidate pairs across stationarity, half-life, and Hurst exponent.
Output: pair_scores.csv saved to data/processed/

Run order: this is the FIRST EDA script.
"""
import pandas as pd
import numpy as np
from utils.data_io.fetch import fetch_pair
from utils.statistics.stationarity import adf_test, kpss_test, engle_granger
from utils.statistics.ou_process import half_life
from utils.statistics.hurst import hurst_rs, variance_ratio

# ── 1. Candidate pairs ───────────────────────────────────────────────────────
PAIRS = [
    ("EUR", "GBP"),
    ("AUD", "NZD"),
    ("EUR", "CHF"),
    ("EUR", "SEK"),
    ("EUR", "NOK"),
    ("GBP", "CHF"),
]
START, END = "2019-01-01", "2024-12-31"

# ── 2. Fetch ─────────────────────────────────────────────────────────────────
# data = {f"{b}/{q}": fetch_pair(b, q, START, END) for b, q in PAIRS}

# ── 3. Score each pair ───────────────────────────────────────────────────────
# results = []
# for name, series in data.items():
#     log_s = np.log(series.dropna())
#     adf = adf_test(log_s)
#     hl  = half_life(log_s)
#     h   = hurst_rs(log_s)
#     vr  = variance_ratio(log_s)
#     results.append({
#         "pair":          name,
#         "adf_pvalue":    adf["pvalue"],
#         "adf_stationary":adf["stationary_5pct"],
#         "half_life_days":hl,
#         "hurst":         h,
#         "vr_lag4":       vr[4],
#         "vr_lag16":      vr[16],
#     })
#
# df = pd.DataFrame(results).sort_values("half_life_days")
# df.to_csv("data/processed/pair_scores.csv", index=False)
# print(df.to_string())
