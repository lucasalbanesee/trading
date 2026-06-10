"""
Kalman filter for dynamic hedge ratio estimation.
Replaces static OLS beta with a time-varying estimate.
"""
import numpy as np
import pandas as pd


def kalman_hedge_ratio(
    y: pd.Series,
    x: pd.Series,
    delta: float = 1e-4,
    Ve: float = 0.001,
) -> pd.DataFrame:
    """
    Estimate time-varying hedge ratio β_t such that:
        spread_t = y_t - β_t · x_t

    delta controls how fast β is allowed to drift (higher = faster adaptation).
    Ve  controls observation noise.

    Returns DataFrame with columns: beta, spread, zscore
    """
    y = y.values
    x = x.values
    n = len(y)

    # State: [beta, alpha]
    beta = np.zeros(n)
    alpha = np.zeros(n)
    P = np.eye(2)
    Q = delta / (1 - delta) * np.eye(2)  # process noise

    spread = np.zeros(n)

    for t in range(1, n):
        # Observation matrix
        F = np.array([[x[t], 1]])
        # Predict
        P = P + Q
        # Innovation
        yhat = F @ np.array([beta[t - 1], alpha[t - 1]])
        e = y[t] - yhat[0]
        S = F @ P @ F.T + Ve
        K = P @ F.T / S[0, 0]
        # Update
        state = np.array([beta[t - 1], alpha[t - 1]]) + K.flatten() * e
        beta[t] = state[0]
        alpha[t] = state[1]
        P = (np.eye(2) - np.outer(K.flatten(), F.flatten())) @ P
        spread[t] = y[t] - beta[t] * x[t] - alpha[t]

    spread_s = pd.Series(spread, index=pd.RangeIndex(n))
    zscore = (spread_s - spread_s.expanding().mean()) / spread_s.expanding().std()

    return pd.DataFrame({"beta": beta, "alpha": alpha, "spread": spread, "zscore": zscore})
