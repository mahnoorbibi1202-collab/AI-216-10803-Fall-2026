PART A:
from pathlib import Path
import pandas as pd

DATA_PATH = Path(__file__).resolve().parent / "data" / "penguins.csv"

penguins = pd.read_csv(DATA_PATH)

print("First 5 Rows:")
print(penguins.head())

print("Last 3 Rows:")
print(penguins.tail(3))

print("Shape:")
print(penguins.shape)

print("Columns:")
print(penguins.columns)

print("Data Types:")
print(penguins.dtypes)

PART B:
print("Dataset Information:")
print(penguins.info())

print("Statistical Summary:")
print(penguins.describe())

print("Missing Values:")
print(penguins.isnull().sum())

print("Species Count:")
print(penguins["species"].value_counts())

print("Average Body Mass:")
print(penguins["body_mass_g"].mean())

PART C:
penguins_copy = penguins.copy()

penguins_new = penguins_copy.assign(
    body_mass_kg=penguins_copy["body_mass_g"] / 1000,
    flipper_length_cm=penguins_copy["flipper_length_mm"] / 10,
    bill_ratio=penguins_copy["bill_length_mm"] /
    penguins_copy["bill_depth_mm"].where(
        penguins_copy["bill_depth_mm"] > 0
    )
)

print("New Columns:")
print(penguins_new[
    ["body_mass_kg", "flipper_length_cm", "bill_ratio"]
].head())

print("New Data Types:")
print(penguins_new.dtypes)
