# Mean Reversion — Mathematical Framework

## Ornstein-Uhlenbeck Process

The spread S_t between two cointegrated instruments follows:

    dS_t = κ(μ − S_t)dt + σ dW_t

Parameters:
- **κ** (kappa): speed of mean reversion. Higher = faster reversion.
- **μ** (mu): long-run equilibrium mean.
- **σ** (sigma): volatility of the spread.
- **Half-life**: HL = ln(2) / κ  [in same units as dt]

## OLS Estimation (AR(1) approximation)

Discretise at unit time steps:

    ΔS_t = α + β · S_{t−1} + ε_t

Then:
    κ ≈ −β
    μ ≈ α / κ
    HL = −ln(2) / ln(1 + β)

## Z-score

    z_t = (S_t − μ̂) / σ̂

Entry: |z_t| > z_entry (typically 2.0)
Exit:  |z_t| < z_exit  (typically 0.5)
Stop:  |z_t| > z_stop  (typically 3.5)

## Cointegration

Two series y_t and x_t are cointegrated if there exists β such that:

    e_t = y_t − β · x_t

is stationary (I(0)). β is the hedge ratio (estimated via OLS or Kalman).

## References
- Avellaneda & Lee (2010) — Statistical Arbitrage in the U.S. Equities Market
- Ernie Chan — Algorithmic Trading (Chapter 3)
- Hamilton — Time Series Analysis (Chapter 19)
