import joblib
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[1]

PIPELINE_PATH = BASE_DIR / "saved_models" / "placement_pipeline.pkl"

pipeline = joblib.load(PIPELINE_PATH)


def predict(student):

    df = pd.DataFrame([student])

    prediction = pipeline.predict(df)[0]

    probability = pipeline.predict_proba(df)[0][1]

    return {
        "prediction": "Placed" if prediction == 1 else "Not Placed",
        "probability": round(probability * 100, 2)
    }