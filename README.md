# trading

Quant research & strategy development.

## Structure
```
trading/
├── strategies/          # one folder per strategy
│   └── mean_reversion/
│       ├── strategy.py
│       └── config.yaml
├── eda/                 # numbered EDA scripts (run in order)
│   ├── 01_pair_selection.py
│   ├── 02_cointegration.py
│   └── 03_signal_analysis.py
├── utils/               # shared code imported by strategies
│   ├── statistics.py    # ADF, KPSS, Hurst, half-life, OU fit
│   ├── signals.py       # z-score entry/exit logic
│   └── backtest.py      # walk-forward engine, metrics
├── data/
│   ├── raw/             # never modified after download
│   └── processed/       # cleaned, feature-engineered
├── notebooks/           # scratch exploration
├── tests/               # pytest
└── results/             # backtest outputs (gitignored)
```

## Setup
```bash
pip install -r requirements.txt
export PYTHONPATH=$PYTHONPATH:$(pwd)
pytest tests/
```
