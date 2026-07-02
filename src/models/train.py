import joblib
import pandas as pd

from sklearn.pipeline import Pipeline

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

from src.data.preprocess import get_train_test_data
from src.utils.config import MODELS


def train_models():

    X_train, X_test, y_train, y_test, preprocessor = get_train_test_data()

    print("Preprocessing Loaded Successfully!")
    print(f"Training Samples : {X_train.shape}")
    print(f"Testing Samples  : {X_test.shape}")

    models = {
        "Logistic Regression": LogisticRegression(max_iter=1000),
        "Decision Tree": DecisionTreeClassifier(random_state=42),
        "Random Forest": RandomForestClassifier(random_state=42),
        "XGBoost": XGBClassifier(
            eval_metric="logloss",
            random_state=42
        ),
        "LightGBM": LGBMClassifier(random_state=42),
        "CatBoost": CatBoostClassifier(
            verbose=False,
            random_state=42
        )
    }

    results = []

    best_pipeline = None
    best_accuracy = 0

    for name, model in models.items():

        print(f"\nTraining {name}...")

        pipeline = Pipeline([
            ("preprocessor", preprocessor),
            ("model", model)
        ])

        pipeline.fit(X_train, y_train)

        predictions = pipeline.predict(X_test)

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
            best_pipeline = pipeline

    results_df = pd.DataFrame(results)

    print("\n================ MODEL COMPARISON ================\n")
    print(results_df.sort_values("Accuracy", ascending=False))

    MODELS.mkdir(parents=True, exist_ok=True)

    joblib.dump(
        best_pipeline,
        MODELS / "placement_pipeline.pkl"
    )

    print("\n========================================")
    print("Pipeline Saved Successfully!")
    print(f"Best Accuracy : {best_accuracy:.4f}")
    print("========================================")


if __name__ == "__main__":
    train_models()