
from pathlib import Path
from urllib.parse import urlparse

import pandas as pd


BASE_DIR = Path(__file__).resolve().parent
DATASET_PATH = BASE_DIR / "dataset" / "PhiUSIIL_Phishing_URL_Dataset.csv"

df = pd.read_csv(DATASET_PATH, usecols=["URL", "label"])

df["hostname"] = df["URL"].astype(str).apply(
    lambda url: (urlparse(url).hostname or "").lower().rstrip(".")
)

test_domains = [
    "google.com",
    "www.google.com",
    "wikipedia.org",
    "www.wikipedia.org",
    "microsoft.com",
    "www.microsoft.com",
    "example.com",
    "www.example.com",
]

for domain in test_domains:
    matches = df[df["hostname"] == domain]

    print(f"\n{'=' * 55}")
    print(f"Domain: {domain}")
    print("Total matching URLs:", len(matches))

    if matches.empty:
        print("No exact hostname matches found.")
        continue

    print("\nLabel counts (0 = phishing, 1 = legitimate):")
    print(
        matches["label"]
        .value_counts()
        .sort_index()
        .to_string()
    )

    print("\nSample URLs:")
    print(matches[["URL", "label"]].head(5).to_string(index=False))
