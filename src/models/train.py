import pandas as pd
from pathlib import Path
import joblib

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder

from sklearn.linear_model import LogisticRegression
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier

from xgboost import XGBClassifier
from lightgbm import LGBMClassifier
from catboost import CatBoostClassifier

from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
)

# ------------------------------------------------
# Load Dataset
# ------------------------------------------------

BASE_DIR = Path(__file__).resolve().parents[2]
DATA_PATH = BASE_DIR / "datasets" / "raw" / "placement.csv"

df = pd.read_csv(DATA_PATH)

# ------------------------------------------------
# Data Cleaning
# ------------------------------------------------

df.drop(columns=["student_id", "salary_package_lpa"], inplace=True)

df["placement_status"] = df["placement_status"].map({
    "Placed": 1,
    "Not Placed": 0
})

categorical_columns = [
    "gender",
    "branch",
    "college_tier",
    "volunteer_experience"
]

encoders = {}

for col in categorical_columns:
    le = LabelEncoder()
    df[col] = le.fit_transform(df[col])
    encoders[col] = le

# ------------------------------------------------
# Split Data
# ------------------------------------------------

X = df.drop("placement_status", axis=1)
y = df["placement_status"]

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y
)

# ------------------------------------------------
# Models
# ------------------------------------------------

models = {
    "Logistic Regression": LogisticRegression(max_iter=1000),
    "Decision Tree": DecisionTreeClassifier(random_state=42),
    "Random Forest": RandomForestClassifier(random_state=42),
    "XGBoost": XGBClassifier(eval_metric="logloss"),
    "LightGBM": LGBMClassifier(),
    "CatBoost": CatBoostClassifier(verbose=False)
}

results = []

best_model = None
best_accuracy = 0

# ------------------------------------------------
# Training Loop
# ------------------------------------------------

for name, model in models.items():

    print(f"\nTraining {name}...")

    model.fit(X_train, y_train)

    predictions = model.predict(X_test)

    accuracy = accuracy_score(y_test, predictions)

    precision = precision_score(y_test, predictions)

    recall = recall_score(y_test, predictions)

    f1 = f1_score(y_test, predictions)

    results.append({
        "Model": name,
        "Accuracy": accuracy,
        "Precision": precision,
        "Recall": recall,
        "F1 Score": f1
    })

    if accuracy > best_accuracy:
        best_accuracy = accuracy
        best_model = model

# ------------------------------------------------
# Results
# ------------------------------------------------

results_df = pd.DataFrame(results)

print("\n")
print(results_df.sort_values("Accuracy", ascending=False))

# ------------------------------------------------
# Save Best Model
# ------------------------------------------------

SAVE_DIR = BASE_DIR / "saved_models"

SAVE_DIR.mkdir(exist_ok=True)

joblib.dump(best_model, SAVE_DIR / "best_model.pkl")

print("\nBest model saved successfully!")