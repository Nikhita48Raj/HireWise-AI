import pandas as pd

from sklearn.compose import ColumnTransformer
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder

from src.utils.config import RAW_DATA

DATA_PATH = RAW_DATA / "placement.csv"


def load_data():
    """
    Load and clean the dataset.
    """

    df = pd.read_csv(DATA_PATH)

    # Drop columns that are not useful
    df.drop(columns=["student_id", "salary_package_lpa"], inplace=True)

    # Convert target to binary
    df["placement_status"] = df["placement_status"].map({
        "Placed": 1,
        "Not Placed": 0
    })

    return df


def get_train_test_data():

    df = load_data()

    X = df.drop("placement_status", axis=1)
    y = df["placement_status"]

    categorical_features = [
        "gender",
        "branch",
        "college_tier",
        "volunteer_experience"
    ]

    numeric_features = [
        col for col in X.columns
        if col not in categorical_features
    ]

    preprocessor = ColumnTransformer(
        transformers=[
            (
                "cat",
                OneHotEncoder(handle_unknown="ignore"),
                categorical_features,
            ),
            (
                "num",
                "passthrough",
                numeric_features,
            ),
        ]
    )

    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.20,
        random_state=42,
        stratify=y,
    )

    return (
        X_train,
        X_test,
        y_train,
        y_test,
        preprocessor,
    )