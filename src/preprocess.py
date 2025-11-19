"""Preprocessing utilities for biosignals.

Functions: detrend_signal
"""
from typing import Sequence

import numpy as np
from scipy import signal as sp


def detrend_signal(sig: Sequence[float]) -> np.ndarray:
    """Remove linear trend from the signal.

    Parameters
    ----------
    sig: Sequence[float]
        1D signal samples.

    Returns
    -------
    np.ndarray
        Detrended signal.
    """
    arr = np.asarray(sig, dtype=float)
    return sp.detrend(arr)
