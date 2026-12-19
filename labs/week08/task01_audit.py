import pandas as pd

# Load Dataset
df = pd.read_csv("data/study_space_observations.csv")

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

# 8. Space Type Frequencies
print("\nSpace Type Frequencies:")
print(df["space_type"].value_counts(dropna=False))
