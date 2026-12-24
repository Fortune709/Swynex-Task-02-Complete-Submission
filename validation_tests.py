#!/usr/bin/env python3
"""Run the three acceptance checks for Swynex Task 02."""
from pathlib import Path
import pandas as pd
from normalize_expression import normalize_counts

folder = Path(__file__).resolve().parent
source = pd.read_csv(folder / 'practice-data.csv')
results = []

# T01: normal input
try:
    output = normalize_counts(source)
    ok = len(output) == len(source) and output['normalized_count_cpm'].notna().all()
    results.append(['T01', 'Normal input', 'Normalize all supplied rows and produce finite CPM values.',
                    f'{len(output)} rows normalized; CPM column produced.', 'PASS' if ok else 'FAIL',
                    'normalized_counts.csv; normal input execution'])
except Exception as exc:
    results.append(['T01', 'Normal input', 'Normalize all supplied rows and produce finite CPM values.',
                    f'{type(exc).__name__}: {exc}', 'FAIL', 'Normal input execution'])

# T02: empty input
try:
    normalize_counts(source.iloc[0:0].copy())
    results.append(['T02', 'Missing or empty input', 'Reject empty input.', 'No error raised.', 'FAIL',
                    'Empty DataFrame execution'])
except ValueError as exc:
    ok = 'Input data is empty' in str(exc)
    results.append(['T02', 'Missing or empty input', 'Reject empty input.', f'ValueError: {exc}',
                    'PASS' if ok else 'FAIL', 'Empty DataFrame execution; captured validation message'])

# T03: invalid zero library size
bad = source.head(1).copy()
bad.loc[bad.index[0], 'library_size'] = 0
try:
    normalize_counts(bad)
    results.append(['T03', 'Constraint violation', 'Reject library_size equal to zero.', 'No error raised.', 'FAIL',
                    'Synthetic test row with library_size=0'])
except ValueError as exc:
    ok = 'library_size must be greater than zero' in str(exc)
    results.append(['T03', 'Constraint violation', 'Reject library_size equal to zero.', f'ValueError: {exc}',
                    'PASS' if ok else 'FAIL', 'Synthetic test row with library_size=0; captured validation message'])

columns = ['test_id', 'test_case', 'expected', 'observed', 'pass_fail', 'evidence']
pd.DataFrame(results, columns=columns).to_csv(folder / 'validation-results.csv', index=False)
print(pd.DataFrame(results, columns=columns).to_string(index=False))
if any(row[4] != 'PASS' for row in results):
    raise SystemExit(1)
