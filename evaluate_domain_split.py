
from pathlib import Path

import joblib
import pandas as pd

from sklearn.model_selection import GroupShuffleSplit
from sklearn.metrics import classification_report, confusion_matrix
from sklearn.ensemble import RandomForestClassifier
from sklearn.impute import SimpleImputer
from sklearn.pipeline import make_pipeline

from features.url_features import extract_features


BASE_DIR = Path(__file__).resolve().parent
DATASET_PATH = BASE_DIR / "dataset" / "PhiUSIIL_Phishing_URL_Dataset.csv"

print("Loading dataset...")
df = pd.read_csv(DATASET_PATH)

df = df.dropna(subset=["URL", "label", "Domain"]).copy()
df["Domain"] = df["Domain"].astype(str).str.lower()

print("Extracting URL features...")
X = pd.DataFrame(
    [extract_features(url) for url in df["URL"].astype(str)]
)

y = df["label"].astype(int)
groups = df["Domain"]

print("Dataset shape:", X.shape)
print("Unique domains:", groups.nunique())

splitter = GroupShuffleSplit(
    n_splits=1,
    test_size=0.20,
    random_state=42
)

train_idx, test_idx = next(
    splitter.split(X, y, groups=groups)
)

X_train = X.iloc[train_idx]
X_test = X.iloc[test_idx]
y_train = y.iloc[train_idx]
y_test = y.iloc[test_idx]

print("Training URLs:", len(X_train))
print("Testing URLs:", len(X_test))
print("Training domains:", groups.iloc[train_idx].nunique())
print("Testing domains:", groups.iloc[test_idx].nunique())

model = make_pipeline(
    SimpleImputer(strategy="median"),
    RandomForestClassifier(
        n_estimators=100,
        random_state=42,
        class_weight="balanced",
        n_jobs=-1
    )
)

print("\nTraining model on training domains...")
model.fit(X_train, y_train)

predictions = model.predict(X_test)

print("\nClassification report:")
print(
    classification_report(
        y_test,
        predictions,
        zero_division=0
    )
)

print("\nConfusion matrix:")
print(confusion_matrix(y_test, predictions))

print("\nDomain-based evaluation completed.")
print("This script does not replace your saved model.")
