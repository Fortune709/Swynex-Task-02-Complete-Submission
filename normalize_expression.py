#!/usr/bin/env python3
"""Swynex Task 02: normalize expression counts by library size (CPM)."""
from pathlib import Path
import pandas as pd

REQUIRED = ["sample_id", "gene_id", "condition", "raw_count", "library_size"]

def normalize_counts(data: pd.DataFrame) -> pd.DataFrame:
    missing = [name for name in REQUIRED if name not in data.columns]
    if missing:
        raise ValueError("Missing required columns: " + ", ".join(missing))
    if data.empty:
        raise ValueError("Input data is empty; at least one record is required.")
    if data[REQUIRED].isna().any().any():
        raise ValueError("Input contains missing values in required fields.")
    for name in ("raw_count", "library_size"):
        if not pd.api.types.is_numeric_dtype(data[name]):
            raise ValueError(f"{name} must be numeric.")
    if (data["raw_count"] < 0).any():
        raise ValueError("raw_count must be non-negative.")
    if (data["library_size"] <= 0).any():
        raise ValueError("library_size must be greater than zero.")
    result = data.copy()
    result["normalized_count_cpm"] = (result["raw_count"] / result["library_size"]) * 1_000_000
    return result

def main():
    folder = Path(__file__).resolve().parent
    input_path = folder / "practice-data.csv"
    output_path = folder / "normalized_counts.csv"
    data = pd.read_csv(input_path)
    result = normalize_counts(data)
    result.to_csv(output_path, index=False, float_format="%.6f")
    print(f"Processed {len(result)} records -> {output_path.name}")
    print(f"Zero raw counts: {(data['raw_count'] == 0).sum()}")

if __name__ == "__main__":
    main()
