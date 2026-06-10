# trading

Personal repository for systematic trading research and strategy development.

---

## Structure

```
trading/
├── strategies/          # One folder per strategy, organised by type and asset class
├── eda/                 # Exploratory analysis scripts, numbered to enforce order
├── utils/               # Shared code: statistics, signals, backtest, risk, data
├── data/
│   ├── raw/             # Source data — never modified after download (gitignored)
│   ├── processed/       # Cleaned and feature-engineered data
│   └── cache/           # Auto-generated files (gitignored)
├── notebooks/           # Research, scratch, and presentation notebooks
├── tests/               # Unit and integration tests
├── docs/                # Math write-ups and strategy documentation
├── configs/             # Global configuration files
└── results/             # Backtest outputs and plots (gitignored)
```

---

## Workflow

### 1. Explore
Run scripts in `eda/` to understand the instrument or relationship being traded. Scripts are numbered — work through them in order.

### 2. Implement
Add a folder under `strategies/<type>/<asset_class>/<name>/` containing:
- the strategy logic
- a config file for all tunable parameters
- a README with the thesis and known risks

### 3. Backtest
Use shared utilities in `utils/` to run and evaluate the strategy. Outputs go to `results/` (local only).

### 4. Commit
Commit strategy code and config. Never commit raw data, cache files, or results.

---

## Setup

```bash
pip install -r requirements.txt
export PYTHONPATH=$PYTHONPATH:$(pwd)
cp .env.example .env
pytest tests/
```

---

## Conventions

- Parameters in config files, not hardcoded
- EDA scripts numbered (`01_`, `02_`, ...) to enforce research sequence
- `utils/` contains all reusable logic — strategies stay thin
- `data/raw/`, `data/cache/`, and `results/` are gitignored
