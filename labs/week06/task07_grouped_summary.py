import pandas as pd

# Load the original penguin dataset
df = pd.read_csv("data/penguins.csv")


# Part A — Overall Summaries

print("=" * 50)
print("PART A — OVERALL SUMMARIES")
print("=" * 50)

# 1. Number of penguin records
print("\n1. Total Number of Records:")
print(len(df))

# 2. Average and median body mass
print("\n2. Average Body Mass:")
print(df["body_mass_g"].mean())

print("\nMedian Body Mass:")
print(df["body_mass_g"].median())

# 3. Minimum and maximum flipper length
print("\n3. Minimum Flipper Length:")
print(df["flipper_length_mm"].min())

print("\nMaximum Flipper Length:")
print(df["flipper_length_mm"].max())

# 4. Non-missing body mass records
print("\n4. Non-Missing Body Mass Records:")
print(df["body_mass_g"].count())


# Part B — Frequency Tables

print("\n" + "=" * 50)
print("PART B — FREQUENCY TABLES")
print("=" * 50)

# 1. Number of penguins of each species
print("\n1. Species Frequency:")
print(df["species"].value_counts())

# 2. Number of observations on each island
print("\n2. Island Frequency:")
print(df["island"].value_counts())

# 3. Sex values including missing values
print("\n3. Sex Frequency Including Missing Values:")
print(df["sex"].value_counts(dropna=False))


# Part C — Grouping

print("\n" + "=" * 50)
print("PART C — GROUPED SUMMARIES")
print("=" * 50)

# 1. Per-species summary
species_summary = (
    df.groupby("species")
    .agg(
        record_count=("species", "size"),
        mean_body_mass_g=("body_mass_g", "mean"),
        mean_flipper_length_mm=("flipper_length_mm", "mean")
    )
    .reset_index()
)

print("\n1. Per-Species Summary:")
print(species_summary)

# 2. Per-island summary
island_summary = (
    df.groupby("island")
    .agg(
        observation_count=("island", "size"),
        mean_body_mass_g=("body_mass_g", "mean")
    )
    .reset_index()
)

print("\n2. Per-Island Summary:")
print(island_summary)

# 3. Grouped by species and island
species_island_summary = (
    df.groupby(["species", "island"])
    .agg(
        record_count=("species", "size"),
        mean_body_mass_g=("body_mass_g", "mean")
    )
    .reset_index()
)

print("\n3. Species and Island Summary:")
print(species_island_summary)

# Sort report by mean body mass in descending order
sorted_summary = species_summary.sort_values(
    by="mean_body_mass_g",
    ascending=False
)

print("\nSorted Species Summary (Highest Mean Body Mass First):")
print(sorted_summary)


# Important Distinction — size() and count()

print("\n" + "=" * 50)
print("IMPORTANT DISTINCTION")
print("=" * 50)

# Compare group size and non-missing body mass count
size_count_comparison = (
    df.groupby("species")
    .agg(
        total_group_size=("body_mass_g", "size"),
        non_missing_body_mass=("body_mass_g", "count")
    )
    .reset_index()
)

print("\nSize and Count Comparison:")
print(size_count_comparison)

print("\nExplanation:")
print("size() counts all rows in a group.")
print("count() counts only non-missing values in a column.")


# Verification
print("\n" + "=" * 50)
print("VERIFICATION")
print("=" * 50)

print("Total Species Frequency:")
print(df["species"].value_counts().sum())

print("Expected Total: 344")
