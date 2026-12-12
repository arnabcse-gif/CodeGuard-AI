
import pandas as pd
from pathlib import Path

# Actual ApacheJIT training dataset
INPUT_FILE = Path(
    "dataset/raw/apachejit/dataset/apachejit_train.csv"
)

# Output file for Kripa
OUTPUT_FILE = Path(
    "backend-requirements/real_commits.json"
)

# Actual model candidate features
FEATURES = [
    "la", "ld", "nf", "nd", "ns",
    "ent", "ndev", "age", "nuc",
    "aexp", "arexp", "asexp"
]

# Read original dataset
df = pd.read_csv(INPUT_FILE)

# Include actual commit identifiers and project metadata.
# Do NOT include buggy (target) or fix.
columns = ["commit_id", "project"] + FEATURES

# Select five real records without changing their values
real_records = df[columns].head(5)

# Create output folder if it doesn't exist
OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)

# Export actual records as JSON
real_records.to_json(
    OUTPUT_FILE,
    orient="records",
    indent=2
)

print("Real ApacheJIT records exported successfully!")
print("Records:", len(real_records))
print("Saved at:", OUTPUT_FILE)
print("\nGenerated JSON:")
print(real_records.to_json(orient="records", indent=2))
