# CLAUDE.md

Guidelines for working in this repository with Claude Code.

---

## Repo purpose

Systematic trading research. Strategies are developed through a structured EDA → implement → backtest cycle. Keep everything modular and reproducible.

## Structure rules

- **`strategies/`** — one folder per strategy: `strategies/<type>/<asset_class>/<name>/`. Each folder has its own config file and README.
- **`eda/`** — numbered scripts only. New analysis scripts follow the existing numbering sequence.
- **`utils/`** — all reusable logic lives here. Strategy files import from utils; they do not duplicate math.
- **`data/raw/`** and **`results/`** — gitignored. Never commit data files or backtest outputs.
- **`configs/`** — global settings. Per-strategy parameters go in the strategy's own config file.

## Coding conventions

- Parameters belong in `config.yaml`, not hardcoded in strategy files.
- Keep strategy files thin — orchestration only.
- All shared math, signal generation, and backtest metrics belong in `utils/`.
- Python packages use `__init__.py` to re-export from submodules so imports stay clean.
- `PYTHONPATH` must include the repo root so `from utils.x import y` works everywhere.

## When adding a new strategy

1. Run relevant EDA scripts first — do not skip to implementation.
2. Create `strategies/<type>/<asset_class>/<name>/` with a strategy file, config, and README.
3. Write or extend tests in `tests/` for any new utils code.
4. Commit only code and config — not data or results.

## Git

- Do not commit: `data/raw/`, `data/cache/`, `results/`, `.env`, `__pycache__/`, `*.pyc`, `*.parquet`, `*.csv`.
