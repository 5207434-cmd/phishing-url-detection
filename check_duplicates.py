
from pathlib import Path

import pandas as pd

BASE_DIR = Path(__file__).resolve().parent
DATASET_PATH = (
    BASE_DIR / "dataset" / "PhiUSIIL_Phishing_URL_Dataset.csv"
)

df = pd.read_csv(DATASET_PATH)

print("Total rows:", len(df))
print("Unique URLs:", df["URL"].nunique())

# Check whether identical URLs appear with different labels.
label_counts = df.groupby("URL")["label"].nunique()
conflicting_urls = label_counts[label_counts > 1]

print("URLs with conflicting labels:", len(conflicting_urls))

# Show examples for common domains.
for domain in ["google.com", "www.google.com", "example.com"]:
    matches = df[df["URL"].str.contains(domain, case=False, na=False)]

    print(f"\nMatches for {domain}: {len(matches)}")
    print(matches[["URL", "label"]].head(10).to_string(index=False))
