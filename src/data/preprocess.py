import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from pathlib import Path

# -----------------------------
# Load Dataset
# -----------------------------

BASE_DIR = Path(__file__).resolve().parents[2]
DATA_PATH = BASE_DIR / "datasets" / "raw" / "placement.csv"

df = pd.read_csv(DATA_PATH)

# -----------------------------
# Drop unnecessary columns
# -----------------------------

df.drop(columns=["student_id", "salary_package_lpa"], inplace=True)

# -----------------------------
# Encode Target Variable
# -----------------------------

df["placement_status"] = df["placement_status"].map({
    "Placed": 1,
    "Not Placed": 0
})

# -----------------------------
# Encode Categorical Features
# -----------------------------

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

# -----------------------------
# Split Features and Target
# -----------------------------

X = df.drop("placement_status", axis=1)
y = df["placement_status"]

# -----------------------------
# Train Test Split
# -----------------------------

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

print("Training samples :", X_train.shape)
print("Testing samples :", X_test.shape)