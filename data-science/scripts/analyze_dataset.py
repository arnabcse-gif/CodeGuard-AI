
import pandas as pd
from pathlib import Path

file_path = Path("dataset/raw/apachejit/dataset/apachejit_total.csv")

df = pd.read_csv(file_path)

print("=" * 60)
print("CODEGUARD AI - DATASET QUALITY ANALYSIS")
print("=" * 60)

# 1. Dataset information
print("\n1. DATASET INFORMATION")
print("Shape:", df.shape)
print("\nData types:")
print(df.dtypes)

# 2. Target column distributions
print("\n2. BUGGY COLUMN DISTRIBUTION")
print(df["buggy"].value_counts(dropna=False))

print("\n3. FIX COLUMN DISTRIBUTION")
print(df["fix"].value_counts(dropna=False))

# 3. Duplicate checks
print("\n4. DUPLICATE CHECK")
print("Duplicate rows:", df.duplicated().sum())
print("Duplicate commit IDs:", df["commit_id"].duplicated().sum())

# 4. Numeric statistics
print("\n5. NUMERIC COLUMN STATISTICS")
print(df.describe().T)

# 5. Project distribution
print("\n6. PROJECT DISTRIBUTION")
print(df["project"].value_counts())

print("\nAnalysis completed!")
