# trading

Quant research and strategy development. Focused on systematic mean reversion across forex, equity, and crypto.

---

## Repository Structure

```
trading/
├── strategies/                  # One folder per strategy type → asset class → pair
│   └── mean_reversion/
│       ├── forex/
│       │   ├── base.py          # Shared forex mean reversion logic
│       │   ├── eur_gbp/
│       │   │   ├── strategy.py  # Pair-specific implementation
│       │   │   ├── config.yaml  # Parameters (entry_z, exit_z, window)
│       │   │   └── README.md    # Pair thesis and notes
│       │   ├── aud_nzd/
│       │   └── eur_chf/
│       ├── equity/              # Placeholder
│       └── crypto/              # Placeholder
│
├── eda/                         # Numbered scripts — run in order
│   └── mean_reversion/
│       ├── 01_pair_selection.py     # Score and rank candidate pairs
│       ├── 02_cointegration.py      # Engle-Granger + Johansen tests
│       ├── 03_session_analysis.py   # Session/regime behaviour
│       └── 04_regime_detection.py   # Regime filters
│
├── utils/                       # Shared library — imported by all strategies
│   ├── statistics/              # ADF, KPSS, Johansen, Hurst, OU fit, half-life
│   ├── signals/                 # Z-score bands, Kalman dynamic hedge ratio
│   ├── backtest/                # Sharpe, max drawdown, Calmar, trade summary
│   ├── risk/                    # Kelly fraction, volatility-target sizing
│   ├── data_io/                 # yfinance fetcher with local parquet cache
│   └── plotting/                # Reusable chart helpers
│
├── data/
│   ├── raw/                     # Gitignored — never modified after download
│   ├── processed/               # Feature-engineered, ready for modelling
│   └── cache/                   # Gitignored — auto-generated parquet files
│
├── notebooks/
│   ├── research/                # Long-form exploratory analysis
│   ├── scratch/                 # Throwaway experimentation
│   └── presentations/           # Clean notebooks for sharing
│
├── tests/
│   ├── unit/                    # Utils and pure functions
│   └── integration/             # End-to-end strategy runs
│
├── docs/                        # Math write-ups and strategy documentation
├── configs/                     # Global config (data sources, universe)
├── results/                     # Gitignored — backtest outputs and plots
└── .env.example                 # API keys template — copy to .env
```

---

## Setup

```bash
# 1. Clone and enter the repo
git clone https://github.com/lucasalbanesee/trading.git
cd trading

# 2. Install dependencies
pip install -r requirements.txt

# 3. Set PYTHONPATH so utils/ is importable from anywhere
export PYTHONPATH=$PYTHONPATH:$(pwd)

# 4. Copy env template and fill in API keys if needed
cp .env.example .env

# 5. Run tests to verify everything works
pytest tests/
```

---

## Research Workflow

Every new strategy follows this sequence. Do not skip steps.

### Step 1 — Pair / Instrument Selection
Run `eda/<strategy_type>/01_pair_selection.py`

Score a universe of candidates on spread stability, liquidity, and historical cointegration. Output a shortlist ranked by signal quality.

### Step 2 — Cointegration Tests
Run `eda/<strategy_type>/02_cointegration.py`

Validate the shortlisted pairs with Engle-Granger and Johansen tests. Check p-values, half-life, and hedge ratio stability over multiple windows. Pairs that fail here are dropped.

### Step 3 — Signal & Session Analysis
Run `eda/<strategy_type>/03_session_analysis.py` and `04_regime_detection.py`

Analyse when the spread behaves well (session, volatility regime, macro calendar). Define entry/exit thresholds from the data — do not assume ±2σ.

### Step 4 — Implement the Strategy
Create a folder under `strategies/<type>/<asset_class>/<pair>/`:

```
strategies/mean_reversion/forex/eur_usd/
├── strategy.py    # imports from utils/, reads config.yaml
├── config.yaml    # all tuneable parameters go here, not in code
└── README.md      # thesis, pair rationale, known failure modes
```

Keep `strategy.py` thin. All reusable math belongs in `utils/`.

### Step 5 — Backtest
Run the strategy and write outputs to `results/` (local only, gitignored):

```python
from strategies.mean_reversion.forex.eur_usd.strategy import run
results = run(prices)
# results/ contains equity curves, trade logs, metric summaries
```

Evaluate with `utils/backtest/`: Sharpe, Calmar, max drawdown, win rate.

### Step 6 — Review and Commit
- Commit only `strategy.py`, `config.yaml`, and `README.md` — never data or results
- Write a pair README documenting the thesis, what the EDA showed, and known risks
- Open a PR if the strategy passes backtest quality gates (Sharpe > 1, drawdown < 15%)

---

## Adding a New Strategy Type

1. Create `strategies/<new_type>/` with `__init__.py`
2. Add EDA scripts under `eda/<new_type>/` following the numbered convention
3. Add shared math to `utils/` — one submodule per concern
4. Write unit tests in `tests/unit/`

---

## Utils Reference

| Module | Key functions |
|---|---|
| `utils.statistics` | `adf_test`, `kpss_test`, `johansen_test`, `half_life`, `ou_zscore`, `hurst_rs` |
| `utils.signals` | `zscore_signals`, `generate_signals`, `kalman_hedge_ratio` |
| `utils.backtest` | `summary`, `sharpe`, `max_drawdown`, `calmar` |
| `utils.risk` | `kelly_fraction`, `vol_target_size` |
| `utils.data_io` | `fetch_ohlcv`, `fetch_pair` |

---

## Conventions

- **Config over code** — all parameters live in `config.yaml`, never hardcoded
- **Numbered EDA** — scripts are prefixed `01_`, `02_` to enforce research order
- **Gitignored outputs** — `data/raw/`, `data/cache/`, and `results/` are never committed
- **One pair per folder** — makes it easy to add, remove, or compare pairs independently
- **Thin strategies** — `strategy.py` orchestrates; `utils/` does the math
