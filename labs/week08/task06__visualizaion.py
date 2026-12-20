import os
import pandas as pd
import matplotlib.pyplot as plt

# Step 1: Load Task 4 valid unique data
df = pd.read_csv("data/task04_valid_observations.csv")

# Step 2: Create occupancy_ratio safely (same as Task 5, no divide by zero)
df["occupancy_ratio"] = 0.0
valid_seats = df["seat_capacity"] > 0
df.loc[valid_seats, "occupancy_ratio"] = (
    df.loc[valid_seats, "occupied_seats"] / df.loc[valid_seats, "seat_capacity"]
)
df["occupancy_ratio"] = df["occupancy_ratio"].clip(0, 1)

# Create output folder for plots
out_dir = "outputs/plots"
os.makedirs(out_dir, exist_ok=True)

# ---------------------------------------------------------
# Plot 1: Distribution of occupancy_ratio (Histogram)
# ---------------------------------------------------------
occ_data = df["occupancy_ratio"].dropna()

fig, ax = plt.subplots(figsize=(7, 4.5))
ax.hist(occ_data, bins=8, edgecolor="black")
ax.set_title("Distribution of Occupancy Ratio")
ax.set_xlabel("Occupancy Ratio (0 to 1)")
ax.set_ylabel("Number of Observations")
fig.tight_layout()
fig.savefig(os.path.join(out_dir, "occupancy_ratio_histogram.png"))
plt.close(fig)

# ---------------------------------------------------------
# Plot 2: Noise by Space Type (Boxplot)
# ---------------------------------------------------------
noise_df = df.dropna(subset=["noise_db", "space_type"])
space_types = sorted(noise_df["space_type"].unique())
noise_groups = [noise_df.loc[noise_df["space_type"] == s, "noise_db"] for s in space_types]

fig, ax = plt.subplots(figsize=(7, 4.5))
ax.boxplot(noise_groups, tick_labels=space_types)
ax.set_title("Noise Level by Space Type")
ax.set_xlabel("Space Type")
ax.set_ylabel("Noise (dB)")
fig.tight_layout()
fig.savefig(os.path.join(out_dir, "noise_by_space_type_boxplot.png"))
plt.close(fig)

# ---------------------------------------------------------
# Plot 3: Temperature vs Occupancy Ratio (Scatter Plot)
# ---------------------------------------------------------
scatter_df = df.dropna(subset=["temperature_c", "occupancy_ratio"])

fig, ax = plt.subplots(figsize=(7, 4.5))
for s_type, group_df in scatter_df.groupby("space_type", dropna=False):
    label_name = "missing" if pd.isna(s_type) else str(s_type)
    ax.scatter(
        group_df["temperature_c"],
        group_df["occupancy_ratio"],
        label=label_name,
        alpha=0.8,
    )

ax.set_title("Temperature vs. Occupancy Ratio")
ax.set_xlabel("Temperature (C)")
ax.set_ylabel("Occupancy Ratio (0 to 1)")
ax.legend(title="Space Type")
fig.tight_layout()
fig.savefig(os.path.join(out_dir, "temperature_vs_occupancy_scatter.png"))
plt.close(fig)

print("Saved 3 plots in:", out_dir)
