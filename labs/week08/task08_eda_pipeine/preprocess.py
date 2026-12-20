import pandas as pd


VALID_SPACE_TYPES = {"quiet", "group", "computer"}


def normalize_space_type(value):
    if pd.isna(value):
        return None
    cleaned = str(value).strip().lower()
    if cleaned in VALID_SPACE_TYPES:
        return cleaned
    return "unknown"


def preprocess_dataframe(df):
    work = df.copy()
    work["source_row_number"] = work.index + 1

    # 1. Exact duplicate rows (keep first)
    exact_dup_mask = work.duplicated(keep="first")
    excluded_records = []

    for idx in work.index[exact_dup_mask]:
        row = work.loc[idx]
        excluded_records.append({
            "source_row_number": int(row["source_row_number"]),
            "observation_id": row.get("observation_id", ""),
            "exclusion_reason": "exact_duplicate",
        })

    after_exact = work[~exact_dup_mask].copy()

    # 2. Conflicting observation_id keys (keep first occurrence, exclude conflicting duplicates)
    seen_ids = set()
    conflict_indices = []
    for idx, row in after_exact.iterrows():
        obs_id = row.get("observation_id", None)
        if pd.isna(obs_id) or str(obs_id).strip() == "":
            continue
        key = str(obs_id).strip()
        if key in seen_ids:
            conflict_indices.append(idx)
            excluded_records.append({
                "source_row_number": int(row["source_row_number"]),
                "observation_id": obs_id,
                "exclusion_reason": "conflicting_observation_id",
            })
        else:
            seen_ids.add(key)

    after_conflict = after_exact.drop(index=conflict_indices).copy()

    # 3. Normalize categories and validate required fields / ranges / capacity
    after_conflict["space_type_clean"] = after_conflict["space_type"].apply(normalize_space_type)

    valid_rows = []
    for idx, row in after_conflict.iterrows():
        reasons = []

        obs_id = row.get("observation_id", None)
        if pd.isna(obs_id) or str(obs_id).strip() == "":
            reasons.append("missing_observation_id")

        space_clean = row["space_type_clean"]
        if space_clean not in VALID_SPACE_TYPES:
            reasons.append("invalid_or_unknown_space_type")

        cap = pd.to_numeric(row.get("seat_capacity", None), errors="coerce")
        occ = pd.to_numeric(row.get("occupied_seats", None), errors="coerce")
        noise = pd.to_numeric(row.get("noise_db", None), errors="coerce")
        temp = pd.to_numeric(row.get("temperature_c", None), errors="coerce")

        if pd.isna(cap) or cap <= 0:
            reasons.append("invalid_seat_capacity")
        if pd.isna(occ) or occ < 0:
            reasons.append("invalid_occupied_seats")
        if pd.notna(cap) and pd.notna(occ) and cap > 0 and occ > cap:
            reasons.append("occupied_exceeds_capacity")

        if pd.notna(noise) and (noise < 0 or noise > 150):
            reasons.append("noise_out_of_range")
        if pd.notna(temp) and (temp < -20 or temp > 60):
            reasons.append("temperature_out_of_range")

        if reasons:
            excluded_records.append({
                "source_row_number": int(row["source_row_number"]),
                "observation_id": obs_id,
                "exclusion_reason": ";".join(reasons),
            })
        else:
            record = row.to_dict()
            record["space_type"] = space_clean
            record["seat_capacity"] = float(cap)
            record["occupied_seats"] = float(occ)
            record["noise_db"] = float(noise) if pd.notna(noise) else float("nan")
            record["temperature_c"] = float(temp) if pd.notna(temp) else float("nan")
            record["occupancy_ratio"] = float(occ / cap)
            record["noise_was_missing"] = 1 if pd.isna(noise) else 0
            record["temperature_was_missing"] = 1 if pd.isna(temp) else 0
            valid_rows.append(record)

    valid_df = pd.DataFrame(valid_rows)
    if not valid_df.empty:
        valid_df = valid_df.drop(columns=["space_type_clean"], errors="ignore")

    excluded_df = pd.DataFrame(excluded_records)

    summary = {
        "exact_duplicate_excluded": int(exact_dup_mask.sum()),
        "conflicting_id_excluded": len(conflict_indices),
        "invalid_excluded": int(len(excluded_df) - exact_dup_mask.sum() - len(conflict_indices)) if not excluded_df.empty else 0,
        "total_excluded": int(len(excluded_df)),
        "valid_unique_rows": int(len(valid_df)),
    }

    return valid_df, excluded_df, summary
