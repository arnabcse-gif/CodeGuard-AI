
import pandas as pd
from pathlib import Path

DATA_DIR = Path("dataset/raw/apachejit/dataset")

files = {
    "Total": "apachejit_total.csv",
    "Train": "apachejit_train.csv",
    "Test Large": "apachejit_test_large.csv",
    "Test Small": "apachejit_test_small.csv"
}

datasets = {}

for name, filename in files.items():
    df = pd.read_csv(DATA_DIR / filename)
    datasets[name] = df

print("=" * 65)
print("CODEGUARD AI - TRAIN/TEST SPLIT VALIDATION")
print("=" * 65)

# 1. Dataset size and year range
for name, df in datasets.items():
    print(f"\n{name}")
    print("Rows:", len(df))
    print("Year range:", df["year"].min(), "-", df["year"].max())
    print("Buggy distribution:")
    print(df["buggy"].value_counts(normalize=True).mul(100).round(2))

# 2. Check overlap between train and test
train_ids = set(datasets["Train"]["commit_id"])
large_ids = set(datasets["Test Large"]["commit_id"])
small_ids = set(datasets["Test Small"]["commit_id"])

print("\nOVERLAP CHECK")
print("Train vs Test Large:", len(train_ids & large_ids))
print("Train vs Test Small:", len(train_ids & small_ids))
print("Test Small contained in Test Large:",
      small_ids.issubset(large_ids))

# 3. Check whether all split commits occur in total
total_ids = set(datasets["Total"]["commit_id"])

for name in ["Train", "Test Large", "Test Small"]:
    ids = set(datasets[name]["commit_id"])
    print(f"{name} commits missing from Total:", len(ids - total_ids))

print("\nValidation completed!")
