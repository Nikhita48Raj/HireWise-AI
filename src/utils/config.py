from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[2]

RAW_DATA = BASE_DIR / "datasets" / "raw"
PROCESSED_DATA = BASE_DIR / "datasets" / "processed"
MODELS = BASE_DIR / "saved_models"