"""
Base class for FX mean reversion strategies.
All pair-specific strategies inherit from this.
"""
from abc import ABC, abstractmethod
import pandas as pd
import yaml
from pathlib import Path


class FXMeanReversionBase(ABC):
    def __init__(self, config_path: str | Path):
        with open(config_path) as f:
            self.config = yaml.safe_load(f)
        self.pair_a: str = self.config["pair_a"]
        self.pair_b: str = self.config.get("pair_b")  # None for single-pair OU
        self.entry_z: float = self.config["entry_z"]
        self.exit_z: float = self.config["exit_z"]
        self.stop_z: float = self.config["stop_z"]
        self.hedge_method: str = self.config.get("hedge_method", "ols")

    @abstractmethod
    def build_spread(self, data: dict[str, pd.Series]) -> pd.Series:
        """Construct the tradeable spread from raw price series."""
        ...

    @abstractmethod
    def fit(self, spread: pd.Series) -> dict:
        """Fit OU / cointegration model. Returns parameter dict."""
        ...

    def run(self, data: dict[str, pd.Series]) -> pd.DataFrame:
        from utils.statistics.ou_process import ou_zscore
        from utils.signals.zscore_signals import generate_signals
        spread = self.build_spread(data)
        params = self.fit(spread)
        zscore = ou_zscore(spread, window=self.config.get("zscore_window"))
        signals = generate_signals(zscore, self.entry_z, self.exit_z, self.stop_z)
        signals["spread"] = spread
        signals["zscore"] = zscore
        return signals, params
