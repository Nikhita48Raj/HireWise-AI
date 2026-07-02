import joblib
import pandas as pd

from src.utils.config import MODELS


MODEL = joblib.load(MODELS / "best_model.pkl")
ENCODERS = joblib.load(MODELS / "encoders.pkl")


CATEGORICAL_COLUMNS = [
    "gender",
    "branch",
    "college_tier",
    "volunteer_experience"
]


def predict(student_data: dict):

    df = pd.DataFrame([student_data])

    for column in CATEGORICAL_COLUMNS:
        df[column] = ENCODERS[column].transform(df[column])

    prediction = MODEL.predict(df)[0]

    probability = MODEL.predict_proba(df)[0][1]

    return {
        "prediction": "Placed" if prediction == 1 else "Not Placed",
        "probability": round(probability * 100, 2)
    }


if __name__ == "__main__":

    student = {
        "age": 21,
        "gender": "Female",
        "cgpa": 8.8,
        "branch": "CSE",
        "college_tier": "Tier 1",
        "internships_count": 2,
        "projects_count": 5,
        "certifications_count": 3,
        "coding_skill_score": 90,
        "aptitude_score": 85,
        "communication_skill_score": 88,
        "logical_reasoning_score": 86,
        "hackathons_participated": 3,
        "github_repos": 8,
        "linkedin_connections": 500,
        "mock_interview_score": 82,
        "attendance_percentage": 90,
        "backlogs": 0,
        "extracurricular_score": 75,
        "leadership_score": 80,
        "volunteer_experience": "Yes",
        "sleep_hours": 7,
        "study_hours_per_day": 4
    }

    result = predict(student)

    print("\nPrediction Result")
    print("-----------------")
    print(result)