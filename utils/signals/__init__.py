from .zscore_signals import generate_signals
from .kalman_hedge import kalman_hedge_ratio


def zscore_signals(zscore, entry=2.0, exit=0.5):
    return generate_signals(zscore, entry_threshold=entry, exit_threshold=exit)["signal"]
