def prepare_feature_table(df):
    measurement_columns = [
        "bill_length_mm",
        "bill_depth_mm",
        "flipper_length_mm",
        "body_mass_g"
    ]

    prepared = df.copy()

    # Keep rows with valid positive measurements
    prepared = prepared.dropna(subset=measurement_columns)

    for column in measurement_columns:
        prepared = prepared[prepared[column] > 0]

    # Add new feature columns
    prepared["body_mass_kg"] = prepared["body_mass_g"] / 1000

    prepared["bill_ratio"] = (
        prepared["bill_length_mm"] / prepared["bill_depth_mm"]
    )

    return prepared


def summarize_by_species(df):
    summary = (
        df.groupby("species")
        .agg(
            penguin_count=("species", "size"),
            mean_body_mass_kg=("body_mass_kg", "mean"),
            mean_flipper_length_mm=("flipper_length_mm", "mean")
        )
        .reset_index()
        .sort_values("species")
        .reset_index(drop=True)
    )

    return summary
