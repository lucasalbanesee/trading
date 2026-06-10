"""
Standard backtest performance metrics.
"""
import numpy as np
import pandas as pd


def sharpe(returns: pd.Series, periods_per_year: int = 252) -> float:
    if returns.std() == 0:
        return 0.0
    return (returns.mean() / returns.std()) * np.sqrt(periods_per_year)


def max_drawdown(equity_curve: pd.Series) -> float:
    roll_max = equity_curve.cummax()
    drawdown = (equity_curve - roll_max) / roll_max
    return drawdown.min()


def calmar(returns: pd.Series, periods_per_year: int = 252) -> float:
    ann_return = returns.mean() * periods_per_year
    mdd = abs(max_drawdown((1 + returns).cumprod()))
    return ann_return / mdd if mdd > 0 else np.nan


def summary(returns: pd.Series, periods_per_year: int = 252) -> dict:
    equity = (1 + returns).cumprod()
    return {
        "total_return": equity.iloc[-1] - 1,
        "ann_return": returns.mean() * periods_per_year,
        "ann_vol": returns.std() * np.sqrt(periods_per_year),
        "sharpe": sharpe(returns, periods_per_year),
        "max_drawdown": max_drawdown(equity),
        "calmar": calmar(returns, periods_per_year),
        "win_rate": (returns > 0).mean(),
        "n_trades": (returns != 0).sum(),
    }
