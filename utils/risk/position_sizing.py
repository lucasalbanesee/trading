"""
Position sizing utilities.
"""
import numpy as np


def kelly_fraction(win_rate: float, avg_win: float, avg_loss: float) -> float:
    """Full Kelly. Use half-Kelly in practice (multiply result by 0.5)."""
    if avg_loss == 0:
        return 0.0
    b = avg_win / abs(avg_loss)
    return win_rate - (1 - win_rate) / b


def vol_target_size(
    target_vol: float,
    realized_vol: float,
    account_size: float,
    price: float,
    contract_size: float = 1.0,
) -> float:
    """
    Size a position to target a given annualised volatility contribution.
    Returns number of units (unrounded).
    """
    if realized_vol <= 0:
        return 0.0
    dollar_vol_per_unit = price * contract_size * realized_vol
    target_dollar_vol = account_size * target_vol
    return target_dollar_vol / dollar_vol_per_unit
