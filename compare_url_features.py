
from pathlib import Path

import numpy as np
import pandas as pd

from features.url_features import extract_features


BASE_DIR = Path(__file__).resolve().parent
DATASET_PATH = BASE_DIR / "dataset" / "PhiUSIIL_Phishing_URL_Dataset.csv"

TEST_URLS = [
    "https://www.google.com/",
    "https://www.wikipedia.org/",
    "https://www.microsoft.com/",
]

print("Loading dataset...")
df = pd.read_csv(DATASET_PATH, usecols=["URL", "label"])

print("Extracting dataset features...")
feature_rows = [extract_features(url) for url in df["URL"]]
X = pd.DataFrame(feature_rows)
labels = df["label"].to_numpy()

print(f"Dataset rows: {len(df)}")
print(f"Features: {X.shape[1]}")

for url in TEST_URLS:
    query = pd.Series(extract_features(url))

    # Check for rows with exactly the same 19 feature values.
    exact_match = X.eq(query).all(axis=1)
    matching_indices = np.flatnonzero(exact_match.to_numpy())

    print("\n" + "=" * 70)
    print("TEST URL:", url)
    print("=" * 70)

    print("\nFeature values:")
    print(query.to_string())

    print("\nExact feature matches:", len(matching_indices))

    if len(matching_indices) > 0:
        matching = df.iloc[matching_indices][["URL", "label"]]

        print("\nMatching labels:")
        print(
            matching["label"]
            .map({0: "Phishing", 1: "Legitimate"})
            .value_counts()
            .to_string()
        )

        print("\nExample matching URLs:")
        print(matching.head(10).to_string(index=False))
    else:
        # If no exact match exists, show the closest rows.
        differences = X.subtract(query, axis="columns")
        distances = np.sqrt((differences ** 2).sum(axis=1))
        nearest = np.argsort(distances.to_numpy())[:10]

        print("\nNearest URLs:")
        for index in nearest:
            print(
                f"Distance: {distances.iloc[index]:.10f} | "
                f"Label: {labels[index]} | "
                f"URL: {df.iloc[index]['URL']}"
            )
