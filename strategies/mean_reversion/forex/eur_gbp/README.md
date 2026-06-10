# EUR/GBP Mean Reversion

## Hypothesis
EUR/GBP is cointegrated via the ECB-BoE policy rate differential.
Deviations from the rolling mean revert with a half-life of 3–8 trading days.

## Model
Single-series Ornstein-Uhlenbeck on EUR/GBP log price demeaned by 252-day rolling mean.
Entry on z-score > ±2.0, exit on z-score < ±0.5.

## EDA references
- `eda/mean_reversion/pair_selection/01_pair_scoring.ipynb`
- `eda/mean_reversion/cointegration/02_eurgbp_ou_fit.ipynb`

## Parameters
See `config.yaml`

## Status
[ ] EDA complete
[ ] Walk-forward backtest
[ ] Live paper trading
