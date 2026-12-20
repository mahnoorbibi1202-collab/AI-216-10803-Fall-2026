import os
import matplotlib.pyplot as plt
import pandas as pd


def compute_overall_stats(df):
    if df.empty:
        return {}
    cols = [c for c in ["seat_capacity", "occupied_seats", "occupancy_ratio", "noise_db", "temperature_c"] if c in df.columns]
    stats = {}
    for c in cols:
        s = pd.to_numeric(df[c], errors="coerce").dropna()
        if not s.empty:
            stats[c] = {
                "count": int(s.count()),
                "mean": float(s.mean()),
                "median": float(s.median()),
                "std": float(s.std(ddof=1)) if len(s) > 1 else 0.0,
                "min": float(s.min()),
                "max": float(s.max()),
            }
    return stats


def compute_grouped_summary(df):
    if df.empty:
        return pd.DataFrame()
    grouped = (
        df.groupby("space_type", dropna=False)
        .agg(
            rows=("space_type", "count"),
            mean_occupancy_ratio=("occupancy_ratio", "mean"),
            median_occupancy_ratio=("occupancy_ratio", "median"),
            mean_noise_db=("noise_db", "mean"),
            median_noise_db=("noise_db", "median"),
            mean_temperature_c=("temperature_c", "mean"),
            median_temperature_c=("temperature_c", "median"),
            missing_noise_rows=("noise_was_missing", "sum"),
            missing_temp_rows=("temperature_was_missing", "sum"),
        )
        .reset_index()
        .sort_values("space_type")
    )
    return grouped


def flag_outliers_iqr(df, col="occupancy_ratio"):
    work = df.copy()
    if col not in work.columns or work.empty:
        work[f"{col}_outlier_flag"] = False
        return work
    s = pd.to_numeric(work[col], errors="coerce")
    q1 = s.quantile(0.25)
    q3 = s.quantile(0.75)
    iqr = q3 - q1
    if pd.isna(iqr) or iqr == 0:
        work[f"{col}_outlier_flag"] = False
        return work
    low = q1 - 1.5 * iqr
    high = q3 + 1.5 * iqr
    work[f"{col}_outlier_flag"] = (s < low) | (s > high)
    return work


def build_imputed_feature_table(df):
    # Separate derived table; never overwrite valid_df
    imputed = df.copy()
    for col in ["noise_db", "temperature_c"]:
        if col in imputed.columns:
            med = pd.to_numeric(imputed[col], errors="coerce").median()
            if pd.notna(med):
                imputed[col] = pd.to_numeric(imputed[col], errors="coerce").fillna(med)
    return imputed


def save_plots(df, plots_dir):
    os.makedirs(plots_dir, exist_ok=True)

    # 1. Histogram of occupancy_ratio
    fig, ax = plt.subplots(figsize=(7, 4))
    ax.hist(pd.to_numeric(df["occupancy_ratio"], errors="coerce").dropna(), bins=10)
    ax.set_title("Occupancy Ratio Distribution")
    ax.set_xlabel("Occupancy Ratio")
    ax.set_ylabel("Count")
    fig.tight_layout()
    fig.savefig(os.path.join(plots_dir, "occupancy_ratio_histogram.png"))
    plt.close(fig)

    # 2. Boxplot of noise_db by space_type
    fig, ax = plt.subplots(figsize=(7, 4))
    groups = []
    labels = []
    for space, grp in df.groupby("space_type"):
        vals = pd.to_numeric(grp["noise_db"], errors="coerce").dropna()
        if not vals.empty:
            groups.append(vals.values)
            labels.append(str(space))
    if groups:
        ax.boxplot(groups, tick_labels=labels)
    ax.set_title("Noise (dB) by Space Type")
    ax.set_xlabel("Space Type")
    ax.set_ylabel("Noise (dB)")
    fig.tight_layout()
    fig.savefig(os.path.join(plots_dir, "noise_by_space_type_boxplot.png"))
    plt.close(fig)

    # 3. Scatter plot of temperature_c vs occupancy_ratio
    fig, ax = plt.subplots(figsize=(7, 4))
    temp = pd.to_numeric(df["temperature_c"], errors="coerce")
    occ = pd.to_numeric(df["occupancy_ratio"], errors="coerce")
    mask = temp.notna() & occ.notna()
    ax.scatter(temp[mask], occ[mask])
    ax.set_title("Temperature vs Occupancy Ratio")
    ax.set_xlabel("Temperature (C)")
    ax.set_ylabel("Occupancy Ratio")
    fig.tight_layout()
    fig.savefig(os.path.join(plots_dir, "temperature_vs_occupancy_scatter.png"))
    plt.close(fig)


def explore_dataframe(df, outputs_dir):
    os.makedirs(outputs_dir, exist_ok=True)
    overall_stats = compute_overall_stats(df)
    grouped_df = compute_grouped_summary(df)
    flagged_df = flag_outliers_iqr(df, "occupancy_ratio")

    summary_path = os.path.join(outputs_dir, "summary_by_space_type.csv")
    grouped_df.to_csv(summary_path, index=False)

    plots_dir = os.path.join(outputs_dir, "plots")
    save_plots(flagged_df, plots_dir)

    outlier_count = int(flagged_df["occupancy_ratio_outlier_flag"].sum()) if "occupancy_ratio_outlier_flag" in flagged_df.columns else 0
    return {
        "overall_stats": overall_stats,
        "grouped_summary_path": summary_path,
        "outlier_flags_occupancy_ratio": outlier_count,
    }
