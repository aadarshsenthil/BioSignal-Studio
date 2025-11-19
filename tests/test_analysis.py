"""Unit tests for analysis functions.

These tests create small synthetic signals and check peak detection and HR metrics.
"""
import numpy as np
from src import analysis


def test_bandpass_filter_and_peak_detection_ecg():
    fs = 250.0
    # create synthetic ECG-like signal at 60 bpm
    rng = np.random.default_rng(42)
    t = np.arange(0, 6.0, 1.0/fs)
    signal = 0.01 * np.sin(2 * np.pi * 1.0 * t)
    beat_times = np.arange(0, 6.0, 1.0)
    for bt in beat_times:
        signal += 1.0 * np.exp(-0.5 * ((t - bt) / 0.01)**2)
    signal += 0.02 * rng.normal(size=len(t))

    filt = analysis.bandpass_filter(signal, fs, 0.5, 40.0)
    peaks = analysis.detect_peaks_ecg(filt, fs)
    # expect roughly one peak per second
    assert abs(len(peaks) - len(beat_times)) <= 1


def test_compute_hr_metrics():
    fs = 250.0
    # make peaks every 1s -> 60 bpm
    peaks = np.array([0, 250, 500, 750, 1000])
    metrics = analysis.compute_hr_metrics(peaks, fs)
    assert abs(metrics['mean_hr'] - 60.0) < 1e-6
    assert metrics['sdnn'] == 0.0
