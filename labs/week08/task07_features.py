import pandas as pd

# Load Task 4 valid unique data
df = pd.read_csv("data/task04_valid_observations.csv")
rows_before = len(df)

# ---------------------------------------------------------
# Part A: Categorical indicators (keep original space_type)
# ---------------------------------------------------------
expected_types = ["computer", "group", "quiet"]
space_clean = df["space_type"].where(df["space_type"].isin(expected_types))
dummies = pd.get_dummies(space_clean, prefix="space", dtype=int)

for col in [f"space_{c}" for c in expected_types]:
    if col not in dummies.columns:
        dummies[col] = 0

df_encoded = pd.concat([df, dummies[[f"space_{c}" for c in expected_types]]], axis=1)
assert len(df_encoded) == rows_before, "Row count changed after encoding!"

# ---------------------------------------------------------
# Part B: Preserve missingness BEFORE any imputation
# ---------------------------------------------------------
df_encoded["noise_was_missing"] = df_encoded["noise_db"].isna().astype(int)
df_encoded["temperature_was_missing"] = df_encoded["temperature_c"].isna().astype(int)

# Derived table with overall median imputation (kept separate from raw)
df_imputed = df_encoded.copy()
noise_median = df_imputed["noise_db"].median()
temp_median = df_imputed["temperature_c"].median()

if pd.notna(noise_median):
    df_imputed["noise_db"] = df_imputed["noise_db"].fillna(noise_median)
if pd.notna(temp_median):
    df_imputed["temperature_c"] = df_imputed["temperature_c"].fillna(temp_median)

# ---------------------------------------------------------
# Part C: Min-Max scaling & Standardization (with zero-guard)
# ---------------------------------------------------------
col = "noise_db"
series = df_imputed[col].dropna()

# Min-max scaling
min_val = series.min()
max_val = series.max()
denom_minmax = max_val - min_val
if denom_minmax == 0 or pd.isna(denom_minmax):
    df_imputed[f"{col}_minmax"] = 0.0
else:
    df_imputed[f"{col}_minmax"] = (df_imputed[col] - min_val) / denom_minmax

# Standardization (z-score)
mean_val = series.mean()
std_val = series.std(ddof=0)
if std_val == 0 or pd.isna(std_val):
    df_imputed[f"{col}_zscore"] = 0.0
else:
    df_imputed[f"{col}_zscore"] = (df_imputed[col] - mean_val) / std_val

print("Rows:", len(df_encoded))
print("Indicator cols:", [f"space_{c}" for c in expected_types])
print("Missing flags sum:", df_encoded[["noise_was_missing", "temperature_was_missing"]].sum().to_dict())
print("noise_db median used:", noise_median, "| min:", min_val, "| max:", max_val)
print("Scaled preview:")
print(df_imputed[[col, f"{col}_minmax", f"{col}_zscore"]].head())
