from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parents[2]
RAW_DATA_DIR = BASE_DIR / "datasets" / "raw"


def load_csv(filename):
    """
    Load a CSV file from the raw dataset directory.

    Parameters:
        filename (str): Name of the CSV file.

    Returns:
        pd.DataFrame
    """
    file_path = RAW_DATA_DIR / filename

    if not file_path.exists():
        raise FileNotFoundError(f"{filename} not found in {RAW_DATA_DIR}")

    return pd.read_csv(file_path)