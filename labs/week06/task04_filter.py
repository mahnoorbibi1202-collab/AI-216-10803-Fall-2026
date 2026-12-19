import pandas as pd

# Load the penguin dataset
df = pd.read_csv("penguins.csv")

# Part A — Single Conditions

# 1. All penguins from Biscoe island
biscoe = df[df["island"] == "Biscoe"]
print("1. Penguins from Biscoe Island:")
print("Total records:", len(biscoe))
print(biscoe.head())

# 2. Penguins with body mass >= 4500
heavy = df[df["body_mass_g"] >= 4500]
print("\n2. Penguins with body mass >= 4500:")
print("Total records:", len(heavy))
print(heavy.head())

# 3. All Adelie penguins
adelie = df[df["species"] == "Adelie"]
print("\n3. Adelie Penguins:")
print("Total records:", len(adelie))
print(adelie.head())


# Part B — Compound Conditions

# 1. Gentoo penguins with body mass >= 5000
gentoo_heavy = df[
    (df["species"] == "Gentoo") &
    (df["body_mass_g"] >= 5000)
]
print("\n4. Gentoo penguins with body mass >= 5000:")
print("Total records:", len(gentoo_heavy))
print(gentoo_heavy.head())

# 2. Penguins from Dream or Biscoe island
dream_biscoe = df[df["island"].isin(["Dream", "Biscoe"])]
print("\n5. Penguins from Dream or Biscoe:")
print("Total records:", len(dream_biscoe))
print(dream_biscoe.head())

###  3. Flipper length >= 200 and body mass < 4500
flipper_filter = df[
    (df["flipper_length_mm"] >= 200) &
    (df["body_mass_g"] < 4500)
]
print("\n6. Flipper length >= 200 and body mass < 4500:")
print("Total records:", len(flipper_filter))
print(flipper_filter.head())


### Part C — Safe Subset

HEAVY_MASS_G = 4500

safe_subset = heavy.copy()

safe_subset["heavy_penguin"] = (
    safe_subset["body_mass_g"] >= HEAVY_MASS_G
)

print("\n7. Safe Subset:")
print(safe_subset.head())

print("\nOriginal DataFrame has heavy_penguin column:",
      "heavy_penguin" in df.columns)


