# Swynex Bioinformatics Internship — Task 02
## Normalize expression data

### Deliverable
`normalized_counts.csv` contains the original five input fields plus `normalized_count_cpm`, the library-size-normalized count expressed as counts per million (CPM).

### Input files
- `practice-data.csv`: supplied synthetic practice dataset (160 records; 5 fields).
- `data-dictionary.csv`: definitions and examples for the five input fields.

### Method
For each record, CPM is calculated as:

`normalized_count_cpm = (raw_count / library_size) * 1,000,000`

The calculation scales each raw count by its supplied library size. Original fields are retained unchanged. CPM is stored to six decimal places in the output CSV.

### Quality checks and validation
- `zero_count_inspection.csv` records the number of zero raw counts, non-zero raw counts, zero library sizes, and the observed library-size range.
- `validation-results.csv` records three executed cases: normal input, empty input, and a constraint violation (a synthetic test row with `library_size = 0`). Expected and observed results and evidence are recorded.
- The normal case processes all 160 rows. The supplied input has no zero raw counts and no zero library sizes.
- Empty input is rejected. A zero library size is rejected because division by zero is undefined.

### Reproduce the output
Requires Python 3 and pandas. From this folder, run:

```bash
python normalize_expression.py
python validation_tests.py
```

The script reads `practice-data.csv` and writes `normalized_counts.csv`. It checks required columns, empty input, missing values, numeric count fields, non-negative raw counts, and strictly positive library sizes.

### Assumptions
1. The supplied `library_size` is the denominator intended for each corresponding record.
2. CPM (counts per million) is an appropriate library-size scaling for this assignment's requested normalization.
3. The input is a fictional/synthetic practice dataset, as described in the task materials.
4. No missing values are imputed and no original count values are overwritten.

### Limitations
- CPM corrects for the supplied library-size differences but does not model biological variability or other technical effects.
- This simple scaling is not a substitute for specialized differential-expression normalization/analysis methods.
- Results are educational outputs from synthetic practice data, not validated experimental or clinical evidence.
- The dataset provides one library-size value per row; this workflow uses it as supplied and does not independently estimate library sizes.

### Files included
- `practice-data.csv` — original input copy
- `data-dictionary.csv` — supplied field dictionary
- `normalized_counts.csv` — required normalized output
- `zero_count_inspection.csv` — zero-count and library-size inspection
- `validation-results.csv` and `validation-template-completed.csv` — completed validation record
- `normalize_expression.py` — reproducible processing script
- `validation_tests.py` — reruns the three validation cases and refreshes `validation-results.csv`
- `README.md` — this report
