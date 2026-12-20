# Week 08 - Data Audit and EDA
## Task 1 — Initial Audit Observations (Raw Data)
1. **Shape & identifiers:** Raw CSV has 46 rows and 9 columns with 4 unique `space_id` values (`df.shape`, `df["space_id"].nunique()`).
2. **Missing measurements:** `noise_db` has 4 missing values (8.70%), `temperature_c` has 3 (6.52%), and `occupied_seats` has 1 (2.17%), while required key/type columns have 0 (`df.isna().sum()`, `(df.isna().mean() * 100).round(2)`).
3. **Duplicates & category casing:** There is 1 exact duplicate row, 2 rows with repeated `observation_id`, and inconsistent `space_type` casing/labels (`df.duplicated().sum()`, `df.duplicated(subset=["observation_id"]).sum()`, `df["space_type"].value_counts(dropna=False)`).
  
## Task 2 — Missing Values Policy
1. **Mandatory fields:** `observation_id`, `space_id`, `space_type`, `observed_date`, `hour`, `seat_capacity`, and `occupied_seats` are mandatory for identifying records and calculating occupancy ratios.
2. **Initially missing measurements:** Optional sensor measurements (`noise_db` and `temperature_c`) remain missing initially until keys, categories, and invalid ranges are cleaned in later tasks.
3. **Statistic for future imputation:** If optional measurements are filled later for a derived feature table, we will use the **median** of valid observed values so extreme outliers do not distort the result.
4. **Preserving missingness info:** Before filling any missing values, we will add a boolean indicator column (e.g., `noise_was_missing`) to record which values were originally absent.

# Task 3 — Exact Duplicates vs Conflicting Identifiers

## Overview
This task handles duplicate records and conflicting `observation_id` entries using `task03_duplicates.py`, preserving a deterministic dataset for downstream validation[span_2](start_span)[span_2](end_span)[span_3](start_span)[span_3](end_span).

## Part A — Exact Duplicate Records
- Detects rows whose entire source record has already appeared and prints the related `observation_id` values.
- Builds a DataFrame of distinct complete rows while keeping the first occurrence.

## Part B — Key Conflicts
- Identifies repeated `observation_id` values and compares their rows to see whether the content differs.
- Follows the lab policy: the first source occurrence wins, and the later conflicting row is excluded from main analysis and recorded in the audit output.

## Part C — Important Distinction
- Identifies `space_id` values with multiple observations and explains why records with different observation IDs, dates, or times are not duplicates.

## Required Audit Fields & Checks
- Audit output tracks `source_row`, `observation_id`, and exclusion reasons such as `exact_duplicate` and `conflicting_observation_id`.
- Expected row counts:
  - Original dataset: `46`
  - After exact-row deduplication: `45`
  - After resolving one conflicting ID: `44`
- Keeps the two duplicate-related excluded rows separate from the eight invalid records in Task 4.
-

# Task 4 — Categories, Types, and Domain Validation

## Overview
This task converts the distinct observations from Task 3 into a valid observation table and a reasoned rejection table using `task04_validation.py`[span_3](start_span)[span_3](end_span).

## Part A — Category Normalization
`space_type` is normalized by trimming surrounding whitespace, changing case, and applying only approved category aliases[span_4](start_span)[span_4](end_span). Reporting covers:
- Categories before normalization[span_5](start_span)[span_5](end_span)
- Categories after normalization[span_6](start_span)[span_6](end_span)
- Unrecognized categories (documented and excluded from the valid subset rather than guessed)[span_7](start_span)[span_7](end_span)
- Number of affected rows[span_8](start_span)[span_8](end_span)

## Part B — Type Conversion & Domain Rules
Each record is validated against the data contract:
- Required identifiers (`observation_id`, `space_id`) and ISO `YYYY-MM-DD` `observed_date`[span_9](start_span)[span_9](end_span)
- Whole-number `hour` (0–23), `seat_capacity` (> 0), and `occupied_seats` (0 to `seat_capacity`, inclusive)[span_10](start_span)[span_10](end_span)
- Optional `noise_db` in `[20, 100]` and `temperature_c` in `[15, 40]` when present, keeping missing optional values as missing without silently coercing unexpected text into missing measurements[span_11](start_span)[span_11](end_span)

## Part C — Rejection Audit
Rejected rows are recorded with `observation_id`, `source_row`, and `reason`[span_12](start_span)[span_12](end_span).

## Expected Checks & Boundary Tests
- Unique observations after deduplication: 44 (36 valid, 8 invalid: `OBS-037` through `OBS-044`)[span_13](start_span)[span_13](end_span)
- Boundary tests cover zero occupancy with positive capacity, full capacity, negative occupancy, over-capacity, missing optional noise, noise below 20, and unrecognized categories[span_14](start_span)[span_14](end_span)
- High but allowed readings such as `OBS-022` (94 dB) and `OBS-027` (37 °C) are investigated rather than dropped solely for being high[span_15](start_span)[span_15](end_span)

## Outputs
- `data/task04_valid_observations.csv`[span_16](start_span)[span_16](end_span)
- `data/task04_rejected_observations.csv`[span_17](start_span)[span_17](end_span)
## Task 5: Descriptive Statistics and Outlier Awareness

## Input Data
- Loaded valid unique observations from `data/task04_valid_observations.csv`.

## Part A: Derived Measure
- Added `occupancy_ratio` using safe division (`occupied_seats / seat_capacity`, avoiding division by zero) and clipped values to `[0, 1]`.

## Part B: Numerical Summary
- Reported non-missing `count`, `mean`, `median`, `min`, `max`, `std`, 25th/50th/75th percentiles, and `IQR` for `occupied_seats`, `occupancy_ratio`, `noise_db`, and `temperature_c`.

## Part C: Grouped Summary by `space_type`
- Grouped by `space_type` (sorted) and reported `observations` (`size`), `mean_occupancy_ratio`, `median_occupancy_ratio`, `median_noise_db`, and `mean_temperature_c`.
- Note: `size` counts all rows in a group, while `count` counts only non-missing values.

## Part D: Outlier Check (`noise_db`)
- Computed `Q1`, `Q3`, `IQR`, and bounds `[Q1 - 1.5 * IQR, Q3 + 1.5 * IQR]`.
- In this run, no observations were flagged (`Outliers: []`), and no valid rows were deleted.

## Short Questions
- **When is the median more informative than the mean?** When data is skewed or has extreme values (for example, a sudden spike in `noise_db` during an event), the mean gets pulled while the median stays closer to the typical observation.
- **Why does an IQR flag not prove a value is incorrect?** A statistical flag only marks unusual spread; a high or low reading can still be a real event (such as exams, crowding, or weather), so valid rows should not be automatically dropped without domain checks.
-
## Task 6 — Exploratory Data Analysis Visualizations

1. **Occupancy Ratio Histogram (`outputs/plots/occupancy_ratio_histogram.png`)**
   - What it appears to show: Distribution of observed `occupancy_ratio` values across the dataset.
   - Included/excluded: Uses observed `occupancy_ratio` values derived from valid `seat_capacity > 0` rows; missing values are excluded.
   - What it does not establish: Does not show time-of-day trends or specific room identities.

2. **Noise by Space Type Boxplot (`outputs/plots/noise_by_space_type_boxplot.png`)**
   - What it appears to show: Spread and median comparison of observed `noise_db` across `space_type` groups.
   - Included/excluded: Includes only rows with non-missing `noise_db` and `space_type`.
   - What it does not establish: Does not prove whether any high reading is a sensor error or a real event.

3. **Temperature vs. Occupancy Scatter (`outputs/plots/temperature_vs_occupancy_scatter.png`)**
   - What it appears to show: Association between `temperature_c` and `occupancy_ratio` grouped by `space_type` via legend.
   - Included/excluded: Excludes pairs where `temperature_c` (or `occupancy_ratio`) is missing.
   - What it does not establish: Association does not prove causation, and synthetic campus data does not establish real-world campus behavior.
## Task 7 — Encoding, Scaling, and Reproducibility

- **Part A (Indicators):** Created `space_computer`, `space_group`, and `space_quiet` indicators while keeping `space_type` unchanged and row counts identical; no ordinal ranks were assigned[span_8](start_span)[span_8](end_span).
- **Part B (Missingness):** Added `noise_was_missing` and `temperature_was_missing` before imputation. Kept `df_encoded` with original missingness intact and used overall medians in `df_imputed` so groups with no observed values do not produce `NaN` group medians[span_9](start_span)[span_9](end_span)[span_10](start_span)[span_10](end_span).
- **Part C (Scaling):** Applied min-max scaling and z-score standardization to `noise_db` (after median demo imputation) with zero-division guards for constant columns[span_11](start_span)[span_11](end_span)[span_12](start_span)[span_12](end_span).
- **Part D (Engineering Notes):**
  - What scaling changes / does not change: Changes numeric scale and spread/center, but does not change row order, missingness indicators, or relative ranking within a column[span_13](start_span)[span_13](end_span)[span_14](start_span)[span_14](end_span).
  - Value beyond observed min-max bounds: Falls outside `[0, 1]` unless clipped[span_15](start_span)[span_15](end_span)[span_16](start_span)[span_16](end_span).
  - Training vs. reuse: Future ML pipelines must fit scalers/imputers on training data only and reuse those parameters on validation/test data to prevent leakage[span_17](start_span)[span_17](end_span).
  - Why no train/test split in Week 8 EDA: This is exploratory data preparation and reproducibility, not model training or evaluation[span_18](start_span)[span_18](end_span).

## Task 8 — Engineering Questions

1. **Why audit before preprocessing?** Raw CSV ko bina badle dekhne ke liye taake duplicates, ID conflicts, missing values aur galat ranges ka pata chale.
2. **Which records were excluded?** Exact duplicates, conflicting observation IDs, aur invalid/out-of-range rows exclusion log mein record huin.
3. **Why not auto-delete repeated space_id?** Space type repeated hona normal hai; sirf conflicting/invalid records ko reason ke saath exclude kiya jata hai.
4. **Distinguish real unusual measurement vs input error?** Domain limits (capacity, ratio 0–1, temp/noise range) aur source metadata se check karte hain.
5. **What to preserve for reviewers?** `excluded_rows.csv`, `quality_report.json`, aur missingness flags (`*_was_missing`).
6. **Findings affected by missingness / small sample?** Group averages aur outlier detection chhote sample aur missing noise/temp se affect ho sakte hain.
7. **Changes before ML training?** Train/test split, leakage-free scaling/imputation (fit on train only), aur deterministic feature pipeline.
 
