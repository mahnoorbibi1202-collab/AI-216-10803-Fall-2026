import pandas as pd

df = pd.read_csv("data/penguins.csv")

# Part A

species = df["species"]

selected = df[["species", "island", "body_mass_g"]]

print("Series:")
print(species)
print(species.shape)
print(type(species))

print("DataFrame:")
print(selected)
print(selected.shape)
print(type(selected))


# Part B

print("First five rows:")
print(df.iloc[:5])

print("First three rows and first two columns:")
print(df.iloc[:3, :2])

gentoo = df.loc[df["species"] == "Gentoo", ["species", "island", "body_mass_g"]]

print("Gentoo records:")
print(gentoo)

print("Filtered index:")
print(gentoo.index)

print("First record using position:")
print(gentoo.iloc[0])

print("First record using actual index:")
print(gentoo.loc[gentoo.index[0]])

reset = gentoo.reset_index(drop=True)

print("After resetting index:")
print(reset)
print(reset.index)
