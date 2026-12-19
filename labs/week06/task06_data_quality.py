import pandas as pd

# Load the original Penguin dataset
df = pd.read_csv("data/penguins.csv")

# Four numerical measurement columns
MEASUREMENT_COLUMNS = [
    "bill_length_mm",
    "bill_depth_mm",
    "flipper_length_mm",
    "body_mass_g"
]


# Function to inspect data quality
def audit_data(data, title):

    print("\n" + "=" * 50)
    print(title)
    print("=" * 50)

    # 1. Total number of records
    print("\n1. Total Records:")
    print(len(data))

    # 2. Missing values per column
    print("\n2. Missing Values Per Column:")
    print(data.isna().sum())

    # 3. Exact duplicate rows
    print("\n3. Exact Duplicate Rows:")
    print(data.duplicated().sum())

    # 4. Missing sex values
    print("\n4. Missing Sex Values:")
    print(data["sex"].isna().sum())

    # 5. Nonpositive measurements
    print("\n5. Nonpositive Measurements (<= 0):")

    for column in MEASUREMENT_COLUMNS:
        count = data[column].le(0).sum()
        print(column, ":", count)

    # 6. Categories in species and island
    print("\n6. Species Categories:")
    print(data["species"].dropna().unique())

    print("\nIsland Categories:")
    print(data["island"].dropna().unique())


# Part A — Audit the Original Data

audit_data(df, "PART A — ORIGINAL DATA AUDIT")


# Part B — Verify Your Checks Can Find Problems

# Create a separate modified copy of a few rows
test_data = df.head(5).copy()

# Introduce one negative body mass
test_data.loc[test_data.index[0], "body_mass_g"] = -100

# Introduce one unexpected species name
test_data.loc[test_data.index[1], "species"] = "UnknownSpecies"

# Introduce one exact duplicate row
test_data = pd.concat(
    [test_data, test_data.iloc[[0]]],
    ignore_index=True
)

print("\n\nPART B — INTENTIONALLY CORRUPTED TEST DATA")
print(test_data)

# Run the checks again
audit_data(test_data, "PART B — TEST DATA AUDIT")


# Part C — Interpret the Findings

print("\n\nPART C — INTERPRET THE FINDINGS")

print("1. An exact duplicate row has all values identical,")
print("while two penguins can share the same species but have different records.")

print("\n2. A missing value means information is unavailable,")
print("while a negative measurement is an invalid recorded value.")

print("\n3. Dropping every row with missing sex may remove useful")
print("body measurement records that can still be used for analysis.")
