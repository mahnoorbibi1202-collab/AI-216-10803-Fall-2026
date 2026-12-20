import pandas as pd


def load_raw_csv(csv_path):
    # Read raw CSV without modifying it
    return pd.read_csv(csv_path)


def audit_dataframe(df):
    total_rows = len(df)
    total_cols = len(df.columns)

    missing_by_col = df.isna().sum().to_dict()

    category_variants = {}
    if "space_type" in df.columns:
        raw_vals = df["space_type"].fillna("<MISSING>").astype(str)
        category_variants = raw_vals.value_counts().to_dict()

    exact_dup_mask = df.duplicated(keep=False)
    exact_dup_rows = int(exact_dup_mask.sum())
    exact_dup_indices = df.index[exact_dup_mask].tolist()

    repeated_ids = []
    if "observation_id" in df.columns:
        id_counts = df["observation_id"].value_counts(dropna=True)
        repeated_ids = id_counts[id_counts > 1].index.tolist()

    source_refs = []
    for i in range(total_rows):
        obs_id = df.iloc[i]["observation_id"] if "observation_id" in df.columns else ""
        source_refs.append({"row_index": i, "observation_id": obs_id})

    return {
        "source_rows": total_rows,
        "source_columns": total_cols,
        "missing_by_col": missing_by_col,
        "category_variants": category_variants,
        "exact_duplicate_rows": exact_dup_rows,
        "exact_duplicate_row_indices": exact_dup_indices,
        "repeated_observation_ids": repeated_ids,
        "source_refs": source_refs,
    }
