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
