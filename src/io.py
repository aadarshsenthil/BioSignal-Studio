"""I/O utilities for BioSignal Studio.

Provides small helpers to load bundled sample CSVs or uploaded files.
"""
from typing import Union

import io
import pandas as pd


def load_csv(file: Union[str, io.IOBase]) -> pd.DataFrame:
    """Load a CSV file (path or file-like) into a DataFrame with expected columns.

    Expects columns: 'time', 'signal'. If other column names exist, tries to infer.
    """
    if hasattr(file, "read"):
        df = pd.read_csv(file)
    else:
        df = pd.read_csv(str(file))

    # Basic inference
    cols = [c.lower() for c in df.columns]
    if "time" not in cols or "signal" not in cols:
        # try common alternatives
        if "t" in cols and "value" in cols:
            df = df.rename(columns={df.columns[cols.index('t')]: 'time', df.columns[cols.index('value')]: 'signal'})
        else:
            # fallback: take first two columns
            df = df.rename(columns={df.columns[0]: 'time', df.columns[1]: 'signal'})

    df = df[['time', 'signal']]
    return df


def load_sample_dataset(name: str) -> pd.DataFrame:
    """Load a bundled sample dataset from assets folder.

    Parameters
    ----------
    name: str
        Filename under `assets/` (e.g., 'sample_ecg.csv').
    """
    path = f"/workspaces/BioSignal-Studio/assets/{name}"
    return load_csv(path)
