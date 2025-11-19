"""Core analysis functions: filtering, peak detection, HR metrics.

Implemented functions:
- bandpass_filter
- detect_peaks_ecg
- detect_peaks_ppg
- compute_hr_metrics
"""
from typing import Tuple, List, Dict

import numpy as np
from scipy import signal as sp


def bandpass_filter(signal: np.ndarray, fs: float, lowcut: float, highcut: float, order: int = 4) -> np.ndarray:
    """Butterworth bandpass filter (zero-phase).

    Parameters
    ----------
    signal: np.ndarray
        Input 1D signal.
    fs: float
        Sampling frequency in Hz.
    lowcut: float
        Low cutoff frequency in Hz.
    highcut: float
        High cutoff frequency in Hz.
    order: int
        Filter order.

    Returns
    -------
    np.ndarray
        Filtered signal.
    """
    nyq = 0.5 * fs
    low = max(lowcut / nyq, 1e-6)
    high = min(highcut / nyq, 0.999999)
    b, a = sp.butter(order, [low, high], btype='band')
    return sp.filtfilt(b, a, signal)


def detect_peaks_ecg(signal: np.ndarray, fs: float) -> np.ndarray:
    """Detect R-peaks in ECG using a simplified adaptive threshold and distance.

    Returns indices of detected peaks.
    """
    # Basic preprocessing: absolute derivative and smoothing
    diff = np.abs(np.diff(signal, prepend=signal[0]))
    # smoothing
    window = int(max(1, int(0.02 * fs)))
    kernel = np.ones(window) / window
    env = np.convolve(diff, kernel, mode='same')

    # adaptive threshold: median-based
    thresh = np.median(env) * 3.0
    distance = int(0.25 * fs)  # minimum 250ms between beats
    peaks, props = sp.find_peaks(env, height=thresh, distance=distance)

    # refine peaks to local maxima in original signal near detected points
    refined = []
    half = int(0.03 * fs)
    for p in peaks:
        lo = max(0, p - half)
        hi = min(len(signal) - 1, p + half)
        rel = np.argmax(signal[lo:hi+1])
        refined.append(lo + rel)
    # unique & sorted
    return np.array(sorted(set(refined)), dtype=int)


def detect_peaks_ppg(signal: np.ndarray, fs: float) -> np.ndarray:
    """Detect PPG pulse peaks using find_peaks with different heuristics.

    Returns indices of detected peaks.
    """
    # Smooth the signal a bit
    window = int(max(1, int(0.05 * fs)))
    kernel = np.ones(window) / window
    smooth = np.convolve(signal, kernel, mode='same')

    distance = int(0.4 * fs)  # pulses slower, min 400ms apart
    # prominence relative to std
    prom = np.std(smooth) * 0.5
    peaks, _ = sp.find_peaks(smooth, distance=distance, prominence=prom)
    return peaks.astype(int)


def compute_hr_metrics(peaks: np.ndarray, fs: float) -> Dict[str, np.ndarray]:
    """Compute instantaneous HR and basic HRV metrics from peak indices.

    Returns dictionary with 'inst_hr' (bpm), 'mean_hr', 'sdnn' (ms), 'rmssd' (ms), 'rr_intervals' (ms)
    """
    if len(peaks) < 2:
        return {"inst_hr": np.array([]), "mean_hr": 0.0, "sdnn": 0.0, "rmssd": 0.0, "rr_intervals": np.array([])}

    # RR intervals in seconds
    rr = np.diff(peaks) / fs
    rr_ms = rr * 1000.0
    inst_hr = 60.0 / rr  # bpm
    mean_hr = float(np.mean(inst_hr))
    sdnn = float(np.std(rr_ms, ddof=1)) if len(rr_ms) > 1 else 0.0
    rmssd = float(np.sqrt(np.mean(np.diff(rr_ms)**2))) if len(rr_ms) > 1 else 0.0

    return {"inst_hr": inst_hr, "mean_hr": mean_hr, "sdnn": sdnn, "rmssd": rmssd, "rr_intervals": rr_ms}
