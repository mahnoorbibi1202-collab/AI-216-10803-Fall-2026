import pandas as pd

# Load Dataset
df = pd.read_csv(
    "data/study_space_observations.csv",
    dtype={"observation_id": "string", "space_id": "string"},
)

# 1. Dataset Shape
print("Dataset Shape:")
print(df.shape)

# 2. Column Names
print("\nColumn Names:")
print(df.columns)

# 3. Data Types
print("\nData Types:")
print(df.dtypes)

# 4. First Five Rows
print("\nFirst Five Rows:")
print(df.head())

# 5. Last Five Rows
print("\nLast Five Rows:")
print(df.tail())

# 6. Missing Values
print("\nMissing Values:")
print(df.isnull().sum())

# 7. Unique Space IDs
print("\nUnique Space IDs:")
print(df["space_id"].nunique())
# Missing Values Percentage
print("\nMissing Values Percentage:")
print((df.isna().mean() * 100).round(2))

# Part B — Duplicates & Repeated Keys
exact_dups = df.duplicated().sum()
repeated_obs_ids = df.duplicated(subset=["observation_id"]).sum()
print(f"\nExact duplicate rows: {exact_dups}")
print(f"Repeated observation_id rows: {repeated_obs_ids}")

# Missing Required vs Optional Measurements (column names apne CSV ke mutabiq check kar lena)
required_cols = [c for c in ["observation_id", "space_id", "space_type"] if c in df.columns]
print("\nMissing required columns count:")
print(df[required_cols].isna().sum())

# 8. Space Type Frequencies
print("\nSpace Type Frequencies:")
print(df["space_type"].value_counts(dropna=False))
