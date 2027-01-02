import pandas as pd

# Load dataset
df = pd.read_csv("data/Lab11_equipment_inspections.csv")

# Dataset information
print("Dataset Shape:")
print(df.shape)

print("\nFirst Five Rows:")
print(df.head())

print("\nColumn Names:")
print(df.columns.tolist())

print("\nData Types:")
print(df.dtypes)

# Missing values
print("\nMissing Values:")
print(df.isnull().sum())

# Target distribution
print("\nTarget Class Counts:")
print(df["needs_inspection"].value_counts())

# Target percentages
print("\nTarget Percentages:")
print(df["needs_inspection"].value_counts(normalize=True) * 100)

# Separate features and target
X = df.drop(columns=["record_id", "needs_inspection"])
y = df["needs_inspection"]

print("\nFeature Matrix Shape:")
print(X.shape)

print("\nTarget Shape:")
print(y.shape)
