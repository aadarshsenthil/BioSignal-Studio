# BioSignal Studio — BME 3053C Final Project (Track A)

One-sentence summary: Interactive Streamlit app to load, visualize, and analyze ECG and PPG signals (filtering, peak detection, HR & HRV metrics).

Quick start
-----------

Clone and run locally or in GitHub Codespaces:

```bash
git clone <repo-url>
cd repo-name
pip install -r requirements.txt
streamlit run app.py
```

Usage guide (Step-by-step)
-------------------------
- Step 1: Open the app (`streamlit run app.py`).
- Step 2: Use the left sidebar to pick an example dataset (`sample_ecg.csv` or `sample_ppg.csv`) or upload your own CSV with `time` and `signal` columns. Set the sampling frequency if required.
- Step 3: Choose processing options (bandpass filter, detrend). Check `Detect peaks` and `Compute HR & HRV` then click `Run Analysis`.

Project structure
-----------------
- `app.py` — main Streamlit application.
- `src/io.py` — data loading helpers.
- `src/preprocess.py` — detrending and preprocessing utilities.
- `src/analysis.py` — filtering, peak detection, HR/HRV computations.
- `src/visuals.py` — Plotly visualization helpers.
- `assets/` — sample datasets and screenshot placeholders.
- `scripts/generate_sample_data.py` — regenerate synthetic sample data.
- `tests/` — unit tests (
  `tests/test_analysis.py`
).
- `.github/workflows/ci.yml` — CI to run tests.
- `requirements.txt` — pinned dependencies.

Data
----
This repository includes synthetic example datasets generated for demonstration:

- `assets/sample_ecg.csv` — synthetic ECG-like signal (deterministic generator in `scripts/generate_sample_data.py`).
- `assets/sample_ppg.csv` — synthetic PPG-like signal.

These are synthetic examples; cite the generator script if reused.

How to run tests
----------------
Run the unit tests with:

```bash
pytest -q
```

Reproducibility & accessibility
-------------------------------
- Plots include axis labels and tooltip interactivity via Plotly.
- Synthetic data generator uses deterministic seeds for reproducibility.
- Data download button exports CSV with `time` and processed `signal` columns.

Where screenshots go
--------------------
Place screenshots in `assets/screenshots/`. Filename examples: `dashboard_view.png`, `peak_detection.png`.

How Copilot was used
--------------------
This repository was scaffolded with assistance from GitHub Copilot in Agent mode. Copilot helped generate code templates and docstrings; all logic was reviewed and adapted to course requirements.

Rubric
------
The course rubric is available at `/mnt/data/bme3053c_final_project_Fall_2025.pdf` (attach to PR or include with submission for graders).
# Project Title

[One-sentence summary of your project]

## Biomedical Context

[Who/what this app or game is for]

## Quick Start Instructions

### Opening the Repository in GitHub Codespaces

[Instructions on how to open this repo in GitHub Codespaces]

### Running the Application

[Exact command(s) to run the app/game, e.g., `pip install streamlit` then `streamlit run app.py` or `DISPLAY=:0 love .`]

## Usage Guide

[Step-by-step explanation with screenshots or text]

- **Step 1:** [Description]
- **Step 2:** [Description]
- **Step 3:** [Description]

## Data Description (optional)

### Data Source

[Where your data came from]



## Project Structure

[Description of the project structure and organization]

