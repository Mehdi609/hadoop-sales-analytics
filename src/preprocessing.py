
import pandas as pd
from pathlib import Path

# 1. Define paths
ROOT = Path(__file__).resolve().parent.parent

INPUT = ROOT / "data/raw/sales.csv"
OUTPUT = ROOT / "data/processed/sales_cleaned.csv"

# 2. Load raw data
df = pd.read_csv(INPUT)

initial_rows = len(df)

# 3. Clean text columns
df["product"] = df["product"].str.strip()
df["city"] = df["city"].str.strip()

df = df.replace(r"^\s*$", pd.NA, regex=True)

# 4. Convert numerical columns
for column in ["id", "quantity", "unit_price"]:
    df[column] = pd.to_numeric(df[column], errors="coerce")

# 5. Remove missing values
df = df.dropna()

# 6. Remove invalid transactions
df = df[
    (df["id"] > 0)
    & (df["quantity"] > 0)
    & (df["unit_price"] > 0)
    & (df["id"] % 1 == 0)
    & (df["quantity"] % 1 == 0)
    & (df["unit_price"] % 1 == 0)
].copy()

# 7. Remove duplicate transaction IDs
df = df.drop_duplicates(subset=["id"])

# 8. Convert columns to integers
df[["id", "quantity", "unit_price"]] = (
    df[["id", "quantity", "unit_price"]].astype(int)
)

# 9. Save cleaned data
OUTPUT.parent.mkdir(parents=True, exist_ok=True)
df.to_csv(OUTPUT, index=False)

# 10. Display processing summary
print("Preprocessing completed")
print(f"Initial rows: {initial_rows}")
print(f"Valid rows: {len(df)}")
print(f"Removed rows: {initial_rows - len(df)}")
print(f"Output: {OUTPUT}")
