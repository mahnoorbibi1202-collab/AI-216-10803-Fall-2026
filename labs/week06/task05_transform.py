import pandas as pd

# Part A — Numeric Text Is Not Always Numeric

raw_records = pd.DataFrame({
    "species": [" adelie ", "GENTOO", "Adelie ", "Chinstrap"],
    "mass_text": ["3750", "4200", "not recorded", None]
})

print("Original DataFrame:")
print(raw_records)

print("\nOriginal Data Types:")
print(raw_records.dtypes)

print("\nMissing Values:")
print(raw_records.isnull().sum())

# Make a copy before transforming
clean_records = raw_records.copy()

# Standardize species names
clean_records["species"] = (
    clean_records["species"].str.strip().str.title()
)

# Convert mass text into numeric values
clean_records["mass_text"] = pd.to_numeric(
    clean_records["mass_text"], errors="coerce"
)

print("\nTransformed DataFrame:")
print(clean_records)

print("\nNew Data Types:")
print(clean_records.dtypes)

print("\nMissing Values After Conversion:")
print(clean_records.isnull().sum())

# Explain missing values
print("\nExplanation:")
print("'not recorded' became NaN because it is not a number.")
print("None was already missing and remains NaN.")


# Part B — Feature Columns on the Real Dataset

penguins = pd.read_csv("penguins.csv")

# Create a copy of the original dataset
penguins_features = penguins.copy()

# Create new feature columns using assign()
penguins_features = penguins_features.assign(
    body_mass_kg=penguins_features["body_mass_g"] / 1000,
    flipper_length_cm=penguins_features["flipper_length_mm"] / 10,
    bill_ratio=(
        penguins_features["bill_length_mm"] /
        penguins_features["bill_depth_mm"].where(
            (penguins_features["bill_depth_mm"].notna()) &
            (penguins_features["bill_depth_mm"] > 0)
        )
    )
)

print("\nNew Feature Columns:")
print(
    penguins_features[
        ["body_mass_kg", "flipper_length_cm", "bill_ratio"]
    ].head()
)

print("\nData Types of New Columns:")
print(
    penguins_features[
        ["body_mass_kg", "flipper_length_cm", "bill_ratio"]
    ].dtypes
)


# Part C — Clear Transformations

print("\nPart C — Clear Transformations")
print("Transformations are performed using vectorized Pandas operations.")
print("Unit conversions are stored in named columns for clarity.")
print("A copy is created to preserve the original dataset.")

# Verify original dataset is unchanged
print("\nOriginal DataFrame Columns:")
print(penguins.columns.tolist())

print("\nTransformed DataFrame Columns:")
print(penguins_features.columns.tolist())
