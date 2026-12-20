# Week 08 - Data Audit and EDA

## Task 1 — Initial Audit Observation
1. **Dataset size:** Source CSV has 46 rows and 9 columns (`df.shape`).
2. **Missing values:** Check per-column missing counts and percentages (`df.isna().sum()`, `(df.isna().mean() * 100).round(2)`).
3. **Duplicates & keys:** Check exact duplicate rows and repeated `observation_id` keys (`df.duplicated().sum()`, `df.duplicated(subset=["observation_id"]).sum()`).
4.
