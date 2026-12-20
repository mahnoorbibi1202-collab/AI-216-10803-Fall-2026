import pandas as pd

# ==========================================
# PART A: Compare Strategies on Small Example
# ==========================================

# Create a small example DataFrame
example = pd.DataFrame({
    "room": ["Q101", "Q102", "G201", "C301"],
    "noise_db": [38.0, None, 55.0, 90.0],
    "occupied_seats": [8, 10, None, 15],
})

# 1. Original table with missing values kept
print("1. Original Table:")
print(example)

# 2. Drop rows where occupied_seats is missing
dropped_seats = example.dropna(subset=["occupied_seats"])
print("\n2. After dropping missing occupied_seats:")
print(dropped_seats)

# 3. Copy the table and fill missing noise_db with the median
filled_noise = example.copy()
median_noise = filled_noise["noise_db"].median()
filled_noise["noise_db"] = filled_noise["noise_db"].fillna(median_noise)
print("\n3. After filling noise_db with median:")
print("Median noise_db:", median_noise)
print(filled_noise)

# 4. Add a boolean column to record which noise_db values were originally missing
flagged = example.copy()
flagged["noise_was_missing"] = flagged["noise_db"].isna()
print("\n4. Flag column for originally missing noise_db:")
print(flagged)



# PART B: Examine the Provided Raw Dataset

# Load the raw dataset
df = pd.read_csv("data/study_space_observations.csv")

print("\n--- PART B: RAW DATASET MISSING VALUES ---")
print("Total rows in raw dataset:", len(df))
print("\nMissing values per column:")
print(df.isna().sum())

# Compare how many rows remain after each drop operation
drop_all = df.dropna()
drop_seats = df.dropna(subset=["occupied_seats"])
drop_noise = df.dropna(subset=["noise_db"])

print("\nRows remaining after df.dropna():", len(drop_all))
print("Rows remaining after dropping missing occupied_seats:", len(drop_seats))
print("Rows remaining after dropping missing noise_db:", len(drop_noise))

# Demonstrate median imputation on a copy without changing raw data
df_copy = df.copy()
df_copy["noise_was_missing"] = df_copy["noise_db"].isna()
raw_noise_median = df_copy["noise_db"].median()
df_copy["noise_db"] = df_copy["noise_db"].fillna(raw_noise_median)

print("\nMedian noise_db on raw dataset:", raw_noise_median)
print("Missing noise_db after filling copy:", df_copy["noise_db"].isna().sum())
