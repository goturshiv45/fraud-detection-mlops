"""Data loading utilities for the fraud detection project."""

from pathlib import Path
import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parents[1]
RAW_DATA_PATH = PROJECT_ROOT / "data" / "raw" / "creditcard.csv"

def load_raw_data(path:Path=RAW_DATA_PATH) -> pd.DataFrame:
    """Loads raw credit card data from file."""
    if not path.exists():
        raise FileNotFoundError(f'Dataset not found: {path}')
    return pd.read_csv(path)
