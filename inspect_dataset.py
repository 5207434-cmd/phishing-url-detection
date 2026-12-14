
from pathlib import Path

import pandas as pd

BASE_DIR = Path(__file__).resolve().parent

DATASET_PATH = (
    BASE_DIR
    / "dataset"
    / "PhiUSIIL_Phishing_URL_Dataset.csv"
)

df = pd.read_csv(DATASET_PATH)

print("Dataset URL examples by label")

for label_value in sorted(df["label"].unique()):
    print(f"\nLabel {label_value}:")

    examples = df.loc[
        df["label"] == label_value, "URL"
    ].head(10)

    for url in examples:
        print(url)

print("\nOverall URL scheme distribution:")

urls = df["URL"].dropna().astype(str).str.lower()

print("Starts with https://:", urls.str.startswith("https://").sum())
print("Starts with http://:", urls.str.startswith("http://").sum())
print(
    "Has no explicit HTTP scheme:",
    (~urls.str.startswith(("http://", "https://"))).sum()
)

# Compare HTTPS usage for phishing and legitimate URLs.
df["https_used"] = (
    df["URL"]
    .fillna("")
    .astype(str)
    .str.lower()
    .str.startswith("https://")
)

print("\nHTTPS usage by label (percentages):")
print("Label 0 = Phishing, Label 1 = Legitimate")

https_distribution = (
    pd.crosstab(
        df["label"],
        df["https_used"],
        normalize="index"
    ) * 100
)

https_distribution = https_distribution.rename(
    columns={
        False: "HTTP or other (%)",
        True: "HTTPS (%)"
    }
)

print(https_distribution.round(2))

print("\nHTTPS usage by label (counts):")

https_counts = pd.crosstab(
    df["label"],
    df["https_used"]
).rename(
    columns={
        False: "HTTP or other",
        True: "HTTPS"
    }
)

print(https_counts)
