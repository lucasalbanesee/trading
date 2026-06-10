"""
EUR/GBP mean reversion strategy.
Spread = EUR/GBP close price (single series OU model).
Could be extended to use ECB-BoE rate differential as cointegrating factor.
"""
import pandas as pd
from strategies.mean_reversion.forex.base import FXMeanReversionBase
from utils.statistics.ou_process import fit_ou_ols
from utils.signals.kalman_hedge import kalman_hedge_ratio
from pathlib import Path

CONFIG = Path(__file__).parent / "config.yaml"


class EURGBPMeanReversion(FXMeanReversionBase):
    def __init__(self):
        super().__init__(CONFIG)

    def build_spread(self, data: dict[str, pd.Series]) -> pd.Series:
        """
        Single-series OU on EUR/GBP log price.
        Alternatively pass 'EURUSD' and 'GBPUSD' to construct synthetically.
        """
        if "EURGBP" in data:
            return data["EURGBP"].apply(lambda x: x).pipe(lambda s: s - s.rolling(252).mean())
        # Synthetic from legs
        return (data["EURUSD"] / data["GBPUSD"]).apply(lambda x: x).pipe(
            lambda s: s - s.rolling(252).mean()
        )

    def fit(self, spread: pd.Series) -> dict:
        return fit_ou_ols(spread)
