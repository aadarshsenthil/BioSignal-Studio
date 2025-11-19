"""Streamlit app for BME 3053C Final Project (Track A).

Lightweight dashboard to load ECG/PPG, apply simple preprocessing, detect peaks,
and compute HR/HRV metrics. Uses modules in `src/`.
"""
import io
from typing import Optional

import numpy as np
import pandas as pd
import streamlit as st

from src import io as data_io
from src import preprocess
from src import analysis
from src import visuals


st.set_page_config(page_title="BioSignal Studio", layout="wide")


def main() -> None:
    with st.sidebar:
        st.title("BioSignal Studio 🫀")
        st.markdown("A lightweight ECG / PPG exploration dashboard for BME 3053C final project.")

        dataset = st.selectbox("Choose example dataset", ["sample_ecg.csv", "sample_ppg.csv", "Upload CSV"])
        uploaded_file = None
        if dataset == "Upload CSV":
            uploaded_file = st.file_uploader("Upload CSV with at least 'time' and 'signal' columns", type=["csv"]) 
        signal_type = st.selectbox("Signal type", ["ECG","PPG"]) 

        fs_input = st.number_input("Sampling frequency (Hz)", value=250.0, min_value=1.0, step=1.0)

        st.markdown("---")
        st.subheader("Processing")
        do_filter = st.checkbox("Apply bandpass filter", value=True)
        col1, col2 = st.columns(2)
        with col1:
            lowcut = st.number_input("Lowcut (Hz)", value=0.5, min_value=0.01, step=0.1)
        with col2:
            highcut = st.number_input("Highcut (Hz)", value=40.0, min_value=1.0, step=0.5)
        detrend = st.checkbox("Detrend signal", value=False)

        st.markdown("---")
        st.subheader("Analysis")
        run_peaks = st.checkbox("Detect peaks", value=True)
        compute_hr = st.checkbox("Compute HR & HRV", value=True)
        simple_classifier = st.checkbox("Simple arrhythmia flag (threshold)", value=False)

        st.markdown("---")
        run_btn = st.button("Run Analysis")
        reset_btn = st.button("Reset")

    # Load data
    df: Optional[pd.DataFrame] = None
    if uploaded_file is not None:
        try:
            df = data_io.load_csv(uploaded_file)
        except Exception:
            st.error("Failed to read uploaded CSV. Ensure it has 'time' and 'signal' columns.")
            return
    else:
        try:
            df = data_io.load_sample_dataset(dataset)
        except Exception:
            st.error(f"Could not load sample dataset {dataset}. Ensure assets exist.")
            return

    if df is None or 'time' not in df.columns or 'signal' not in df.columns:
        st.error("Loaded data must contain 'time' and 'signal' columns.")
        return

    time = df["time"].to_numpy()
    signal = df["signal"].to_numpy()
    fs = float(fs_input)

    if run_btn:
        sig_proc = signal.copy()
        if detrend:
            sig_proc = preprocess.detrend_signal(sig_proc)
        if do_filter:
            sig_proc = analysis.bandpass_filter(sig_proc, fs, lowcut, highcut)

        peaks = np.array([], dtype=int)
        if run_peaks:
            if signal_type == "ECG":
                peaks = analysis.detect_peaks_ecg(sig_proc, fs)
            else:
                peaks = analysis.detect_peaks_ppg(sig_proc, fs)

        hr_results = None
        if compute_hr and len(peaks) > 1:
            hr_results = analysis.compute_hr_metrics(peaks, fs)

        # Simple classifier
        flag = False
        if simple_classifier and hr_results is not None:
            mean_hr = hr_results.get("mean_hr", 0)
            if mean_hr > 120 or mean_hr < 40:
                flag = True

        # Layout
        st.title("BioSignal Studio — Dashboard")
        st.caption("Interactive ECG/PPG viewer with basic processing and HR/HRV metrics.")

        left_col, right_col = st.columns([3,1])

        with left_col:
            fig = visuals.plot_time_series(time, sig_proc, peaks)
            st.plotly_chart(fig, use_container_width=True)

            if st.checkbox("Show PSD", value=False):
                psd_fig = visuals.plot_psd(sig_proc, fs)
                st.plotly_chart(psd_fig, use_container_width=True)

        with right_col:
            st.metric("Detected peaks", len(peaks))
            if hr_results is not None:
                st.metric("Mean HR (bpm)", f"{hr_results['mean_hr']:.1f}")
                st.metric("SDNN (ms)", f"{hr_results['sdnn']:.1f}")
                st.metric("RMSSD (ms)", f"{hr_results['rmssd']:.1f}")
            if flag:
                st.error("Simple arrhythmia flag raised ⚠️")

        st.markdown("**How it works**")
        with st.expander("Details and source links"):
            st.write("- Bandpass filter: `src.analysis.bandpass_filter`\n- Peak detection: `src.analysis.detect_peaks_ecg/ppg`\n- HR metrics: `src.analysis.compute_hr_metrics`")

        # Download results
        if st.button("Download Results (CSV)"):
            out_df = pd.DataFrame({"time": time, "signal": sig_proc})
            buf = io.StringIO()
            out_df.to_csv(buf, index=False)
            st.download_button("Download CSV", buf.getvalue(), file_name="results.csv")

    else:
        st.title("BioSignal Studio — Ready")
        st.info("Select options in the sidebar and press 'Run Analysis' to start.")


if __name__ == "__main__":
    main()
