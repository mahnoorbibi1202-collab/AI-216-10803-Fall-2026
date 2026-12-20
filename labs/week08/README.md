# Week 08 - Data Audit and EDA
## Task 1 — Initial Audit Observations (Raw Data)
1. **Shape & identifiers:** Raw CSV has 46 rows and 9 columns with 4 unique `space_id` values (`df.shape`, `df["space_id"].nunique()`).
2. **Missing measurements:** `noise_db` has 4 missing values (8.70%), `temperature_c` has 3 (6.52%), and `occupied_seats` has 1 (2.17%), while required key/type columns have 0 (`df.isna().sum()`, `(df.isna().mean() * 100).round(2)`).
3. **Duplicates & category casing:** There is 1 exact duplicate row, 2 rows with repeated `observation_id`, and inconsistent `space_type` casing/labels (`df.duplicated().sum()`, `df.duplicated(subset=["observation_id"]).sum()`, `df["space_type"].value_counts(dropna=False)`).
  
