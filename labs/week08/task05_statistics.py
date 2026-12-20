import pandas as pd
pd.set_option("display.max_columns", None)
pd.set_option("display.width", 200)

df = pd.read_csv("data/task04_valid_observations.csv")

# Part A: occupancy_ratio
df["occupancy_ratio"] = 0.0
valid = df["seat_capacity"] > 0
df.loc[valid, "occupancy_ratio"] = df.loc[valid, "occupied_seats"] / df.loc[valid, "seat_capacity"]
df["occupancy_ratio"] = df["occupancy_ratio"].clip(0, 1)

# Part B: stats
cols = ["occupied_seats", "occupancy_ratio", "noise_db", "temperature_c"]
for c in cols:
    s = df[c]
    q1, q2, q3 = s.quantile(0.25), s.quantile(0.50), s.quantile(0.75)
    print(c, "count:", s.count(), "mean:", s.mean(), "median:", q2, "min:", s.min(), "max:", s.max(), "std:", s.std(), "p25:", q1, "p50:", q2, "p75:", q3, "iqr:", q3 - q1)

# Part C: group summary
g = df.groupby("space_type", dropna=False).agg(
    observations=("occupancy_ratio", "size"),
    mean_occupancy_ratio=("occupancy_ratio", "mean"),
    median_occupancy_ratio=("occupancy_ratio", "median"),
    median_noise_db=("noise_db", "median"),
    mean_temperature_c=("temperature_c", "mean"),
).sort_index()
print(g)

# Part D: outliers (flag only, delete nahi karna)
q1 = df["noise_db"].quantile(0.25)
q3 = df["noise_db"].quantile(0.75)
iqr = q3 - q1
low, high = q1 - 1.5 * iqr, q3 + 1.5 * iqr
df["noise_outlier"] = (df["noise_db"] < low) | (df["noise_db"] > high)
print("Outliers:", df[df["noise_outlier"]].index.tolist())
