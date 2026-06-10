"""FX mean reversion — EUR/GBP OU model."""
import yaml
import pandas as pd
from pathlib import Path
from utils.statistics import adf_test, half_life, ou_zscore
from utils.signals import zscore_signals
from utils.backtest import summary

cfg = yaml.safe_load(open(Path(__file__).parent / "config.yaml"))


def run(prices: pd.Series) -> dict:
    spread = prices - prices.rolling(252).mean()
    print("ADF:", adf_test(spread))
    print("Half-life:", round(half_life(spread), 1), "bars")
    z = ou_zscore(spread, window=cfg["zscore_window"])
    pos = zscore_signals(z, entry=cfg["entry_z"], exit=cfg["exit_z"])
    returns = pos.shift(1) * prices.pct_change()
    return summary(returns.dropna())
