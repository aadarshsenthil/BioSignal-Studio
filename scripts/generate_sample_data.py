"""Generate synthetic ECG and PPG sample CSVs into the assets/ folder.

This script is deterministic (seeded) and lightweight so graders can reproduce.
"""
import os
import numpy as np
import pandas as pd


def generate_ecg(duration_s=10.0, fs=250.0):
    t = np.arange(0, duration_s, 1.0/fs)
    # Base rhythm ~1.0 Hz (60 bpm)
    hr = 60.0
    beat_times = np.arange(0, duration_s, 60.0/hr)
    signal = 0.01 * np.sin(2 * np.pi * 1.0 * t)  # baseline
    for bt in beat_times:
        # Add Gaussian R-peak
        signal += 1.0 * np.exp(-0.5 * ((t - bt) / 0.01)**2)
    # small noise
    rng = np.random.default_rng(0)
    signal += 0.02 * rng.normal(size=len(t))
    return pd.DataFrame({"time": t, "signal": signal})


def generate_ppg(duration_s=10.0, fs=125.0):
    t = np.arange(0, duration_s, 1.0/fs)
    hr = 70.0
    beat_times = np.arange(0, duration_s, 60.0/hr)
    signal = 0.2 * np.sin(2 * np.pi * 0.5 * t)
    for bt in beat_times:
        signal += 0.5 * np.exp(-0.5 * ((t - bt) / 0.08)**2)
    rng = np.random.default_rng(1)
    signal += 0.01 * rng.normal(size=len(t))
    return pd.DataFrame({"time": t, "signal": signal})


def main():
    os.makedirs("/workspaces/BioSignal-Studio/assets", exist_ok=True)
    ecg = generate_ecg()
    ppg = generate_ppg()
    ecg.to_csv("/workspaces/BioSignal-Studio/assets/sample_ecg.csv", index=False)
    ppg.to_csv("/workspaces/BioSignal-Studio/assets/sample_ppg.csv", index=False)
    print("Wrote sample_ecg.csv and sample_ppg.csv to assets/")


if __name__ == "__main__":
    main()
