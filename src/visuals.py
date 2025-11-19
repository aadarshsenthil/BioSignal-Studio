"""Visualization helpers using Plotly for interactive Streamlit plots."""
from typing import Sequence, Iterable

import numpy as np
import plotly.graph_objs as go
from scipy import signal as sp


def plot_time_series(time: Sequence[float], signal: Sequence[float], peaks: Iterable[int] = None) -> go.Figure:
    """Return a Plotly Figure with time-series and optional peaks overlayed."""
    fig = go.Figure()
    fig.add_trace(go.Scatter(x=time, y=signal, mode='lines', name='Signal'))
    if peaks is not None and len(peaks) > 0:
        ptimes = np.array(time)[list(peaks)]
        pvals = np.array(signal)[list(peaks)]
        fig.add_trace(go.Scatter(x=ptimes, y=pvals, mode='markers', name='Peaks', marker=dict(color='red', size=6)))

    fig.update_layout(margin=dict(l=10, r=10, t=30, b=30), xaxis_title='Time (s)', yaxis_title='Amplitude')
    return fig


def plot_psd(signal: Sequence[float], fs: float) -> go.Figure:
    """Return a PSD plot using Welch's method."""
    f, pxx = sp.welch(signal, fs=fs, nperseg=min(1024, len(signal)))
    fig = go.Figure()
    fig.add_trace(go.Scatter(x=f, y=10 * np.log10(pxx), mode='lines', name='PSD (dB/Hz)'))
    fig.update_layout(xaxis_title='Frequency (Hz)', yaxis_title='Power (dB/Hz)')
    return fig
