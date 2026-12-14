
import joblib
import pandas as pd

from pathlib import Path
from features.url_features import extract_features


BASE_DIR = Path(__file__).resolve().parent
MODEL_PATH = BASE_DIR / "model" / "phishing_model.joblib"

# Label convention:
# 0 = Phishing
# 1 = Legitimate
#
# These are manually assigned evaluation labels.
# The .invalid URL is a reserved invalid-domain example.
# Suspicious-looking URLs are not necessarily confirmed phishing.

test_cases = [
    ("https://www.google.com/", 1),
    ("https://www.wikipedia.org/", 1),
    ("https://www.microsoft.com/", 1),
    ("https://www.southbankmosaics.com", 1),
    ("https://www.uni-mainz.de", 1),

    ("http://secure-login-verify-example.invalid/account", 0),
    ("http://192.0.2.1/login/verify", 0),
]

model = joblib.load(MODEL_PATH)

actual_labels = []
predicted_labels = []

print("Phishing URL Detector - Evaluation")
print("=" * 65)

for url, actual_label in test_cases:
    features = extract_features(url)
    feature_data = pd.DataFrame([features])

    prediction = int(model.predict(feature_data)[0])
    probabilities = model.predict_proba(feature_data)[0]

    phishing_probability = probabilities[
        list(model.classes_).index(0)
    ]
    legitimate_probability = probabilities[
        list(model.classes_).index(1)
    ]

    actual_labels.append(actual_label)
    predicted_labels.append(prediction)

    actual_text = (
        "Phishing" if actual_label == 0 else "Legitimate"
    )
    predicted_text = (
        "Phishing" if prediction == 0 else "Legitimate"
    )

    result = "CORRECT" if prediction == actual_label else "INCORRECT"

    print(f"\nURL: {url}")
    print(f"Expected: {actual_text}")
    print(f"Predicted: {predicted_text}")
    print(f"Result: {result}")
    print(f"Phishing probability: {phishing_probability:.4f}")
    print(f"Legitimate probability: {legitimate_probability:.4f}")


# Calculate evaluation metrics.
true_positives = sum(
    actual == 0 and predicted == 0
    for actual, predicted in zip(actual_labels, predicted_labels)
)

false_negatives = sum(
    actual == 0 and predicted == 1
    for actual, predicted in zip(actual_labels, predicted_labels)
)

false_positives = sum(
    actual == 1 and predicted == 0
    for actual, predicted in zip(actual_labels, predicted_labels)
)

true_negatives = sum(
    actual == 1 and predicted == 1
    for actual, predicted in zip(actual_labels, predicted_labels)
)

correct = sum(
    actual == predicted
    for actual, predicted in zip(actual_labels, predicted_labels)
)

total = len(test_cases)

print("\n\nEvaluation Summary")
print("=" * 65)
print(f"Total test URLs: {total}")
print(f"Correct predictions: {correct}")
print(f"Incorrect predictions: {total - correct}")
print(f"Accuracy: {correct / total * 100:.2f}%")

print("\nConfusion Matrix Counts")
print(f"True positives (phishing detected): {true_positives}")
print(f"False negatives (phishing missed): {false_negatives}")
print(f"False positives (legitimate flagged): {false_positives}")
print(f"True negatives (legitimate accepted): {true_negatives}")
