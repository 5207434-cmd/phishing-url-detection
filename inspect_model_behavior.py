
from pathlib import Path

import joblib
import pandas as pd

from features.url_features import extract_features


BASE_DIR = Path(__file__).resolve().parent
MODEL_PATH = BASE_DIR / "model" / "phishing_model.joblib"
DATASET_PATH = BASE_DIR / "dataset" / "PhiUSIIL_Phishing_URL_Dataset.csv"

model = joblib.load(MODEL_PATH)
df = pd.read_csv(DATASET_PATH)

print("Saved model classes:", model.classes_)
print("Saved model feature count:", len(model.feature_names_in_))
print("Saved model features:", list(model.feature_names_in_))

print("\nChecking labeled dataset examples...")

for label, description in [
    (0, "Phishing"),
    (1, "Legitimate"),
]:
    examples = df[df["label"] == label].head(5)

    print(f"\nExpected class: {description} ({label})")

    for _, row in examples.iterrows():
        url = str(row["URL"])
        features = pd.DataFrame([extract_features(url)])

        prediction = int(model.predict(features)[0])
        probabilities = model.predict_proba(features)[0]

        print(f"\nURL: {url}")
        print("Actual label:", label)
        print("Predicted label:", prediction)
        print(
            "Phishing probability:",
            round(float(probabilities[0]), 4)
        )
        print(
            "Legitimate probability:",
            round(float(probabilities[1]), 4)
        )
