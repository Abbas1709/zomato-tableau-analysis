"""Clean the raw Zomato dataset WITHOUT changing the schema, so it can be
swapped into the existing Tableau workbook (Replace Data Source) with no broken fields.

Changes: trim whitespace in values, drop exact duplicate rows.
Column names/order are kept exactly as in the raw file (incl. the "Cuisine " header),
because the workbook references [Cuisine ] and already has its own
"Is Bestseller" and "Price Segment" calculated fields.

Usage: python scripts/clean_data.py
"""
import pandas as pd
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
df = pd.read_csv(ROOT / "data/raw/zomato_dataset.csv")

for col in df.columns:
    if not pd.api.types.is_numeric_dtype(df[col]):
        df[col] = df[col].str.strip()

before = len(df)
df = df.drop_duplicates()
print(f"Rows: {before:,} -> {len(df):,} ({before-len(df):,} duplicates removed)")

out = ROOT / "data/processed/zomato_clean.csv"
df.to_csv(out, index=False)
print(f"Saved {out.relative_to(ROOT)}")
