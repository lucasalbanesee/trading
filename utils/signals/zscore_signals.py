"""
Z-score based entry/exit signal generation for mean reversion strategies.
"""
import numpy as np
import pandas as pd


def generate_signals(
    zscore: pd.Series,
    entry_threshold: float = 2.0,
    exit_threshold: float = 0.5,
    stop_threshold: float = 3.5,
) -> pd.DataFrame:
    """
    Classic ±z-score band mean reversion signals.

    Returns DataFrame with columns:
        signal     : +1 (long spread), -1 (short spread), 0 (flat)
        entry_long : bool, entry for long
        entry_short: bool, entry for short
        exit       : bool, exit signal
        stop       : bool, stop-loss hit
    """
    signal = pd.Series(0, index=zscore.index, dtype=int)
    position = 0

    signals = []
    for z in zscore:
        entry_long = entry_short = exit_sig = stop_sig = False
        if position == 0:
            if z < -entry_threshold:
                position = 1
                entry_long = True
            elif z > entry_threshold:
                position = -1
                entry_short = True
        elif position == 1:
            if z > -exit_threshold:
                position = 0
                exit_sig = True
            elif z < -stop_threshold:
                position = 0
                stop_sig = True
        elif position == -1:
            if z < exit_threshold:
                position = 0
                exit_sig = True
            elif z > stop_threshold:
                position = 0
                stop_sig = True
        signals.append((position, entry_long, entry_short, exit_sig, stop_sig))

    df = pd.DataFrame(
        signals,
        index=zscore.index,
        columns=["signal", "entry_long", "entry_short", "exit", "stop"],
    )
    return df
