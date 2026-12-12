
import pandas as pd
from pathlib import Path

DATA_DIR = Path("dataset/raw/apachejit/dataset")

files = [
    "apachejit_total.csv",
    "apachejit_train.csv",
    "apachejit_test_large.csv",
    "apachejit_test_small.csv"
]

for filename in files:
    path = DATA_DIR / filename

    print("\n" + "=" * 60)
    print("FILE:", filename)

    if not path.exists():
        print("File not found!")
        continue

    df = pd.read_csv(path)

    print("Shape:", df.shape)
    print("\nColumns:")
    print(df.columns.tolist())

    print("\nFirst 5 rows:")
    print(df.head())

    print("\nMissing values:")
    print(df.isnull().sum())

print("\nDataset inspection completed!")
