
import joblib
from pathlib import Path

from features.url_features import extract_features


BASE_DIR = Path(__file__).resolve().parent
MODEL_PATH = BASE_DIR / "model" / "phishing_model.joblib"

model = joblib.load(MODEL_PATH)

# Get the trained Random Forest from the pipeline.
random_forest = model.named_steps["randomforestclassifier"]

# Extract the feature names in the same order used during training.
feature_names = list(
    extract_features("https://www.example.com").keys()
)

importance_pairs = sorted(
    zip(feature_names, random_forest.feature_importances_),
    key=lambda item: item[1],
    reverse=True,
)

print("Feature importance (highest to lowest):\n")

for name, importance in importance_pairs:
    print(f"{name:30s} {importance:.4f}")
