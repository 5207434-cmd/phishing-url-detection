
from pathlib import Path
import pandas as pd

dataset_path = (
    Path(__file__).parent
    / "dataset"
    / "PhiUSIIL_Phishing_URL_Dataset.csv"
)

if not dataset_path.exists():
    print("Dataset file not found!")
    print("Expected location:", dataset_path)
else:
    df = pd.read_csv(dataset_path)

    print("\nDataset loaded successfully!")
    print("Dataset shape:", df.shape)

    print("\nColumn names:")
    print(df.columns.tolist())

    print("\nFirst 5 rows:")
    print(df.head().to_string())

    print("\nMissing values:")
    print(df.isnull().sum())

   
print("\nLabel distribution:")
print(df["label"].value_counts())

print("\nDataset column names:")
print(df.columns.tolist())

