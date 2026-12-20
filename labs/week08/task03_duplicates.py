import pandas as pd

# Load raw dataset and keep 1-based source row numbers for auditing
df = pd.read_csv("data/study_space_observations.csv")
df["source_row"] = df.index + 2  # +2 accounts for header row and 0-based index

print("Original row count:", len(df))

# PART A: Exact Duplicate Records

exact_dup_mask = df.duplicated(keep="first")
exact_dups = df[exact_dup_mask]

print("\n--- PART A: EXACT DUPLICATES ---")
print("Exact duplicate count:", len(exact_dups))
if len(exact_dups) > 0:
    print("Observation IDs of exact duplicates:", exact_dups["observation_id"].tolist())
    print("Reason: Entire row matches an earlier row.")

# Keep first occurrence of exact full-row duplicates
distinct_df = df.drop_duplicates(keep="first").copy()
print("Row count after exact-row deduplication:", len(distinct_df))

# Audit records for exact duplicates
audit_rows = []
for _, row in exact_dups.iterrows():
    audit_rows.append({
        "source_row": int(row["source_row"]),
        "observation_id": row["observation_id"],
        "exclusion_reason": "exact_duplicate",
    })


# PART B: Key Conflicts (Repeated observation_id)

repeated_ids = distinct_df[distinct_df.duplicated(subset=["observation_id"], keep=False)]["observation_id"].unique()

print("\n--- PART B: KEY CONFLICTS ---")
print("Repeated observation_id values:", list(repeated_ids))

for obs_id in repeated_ids:
    matches = distinct_df[distinct_df["observation_id"] == obs_id]
    print("\nComparing rows for observation_id:", obs_id)
    print(matches)

# Policy: first source occurrence wins; later conflicting row is excluded
seen_ids = set()
keep_indices = []

for idx, row in distinct_df.iterrows():
    obs_id = row["observation_id"]
    if obs_id not in seen_ids:
        seen_ids.add(obs_id)
        keep_indices.append(idx)
    else:
        audit_rows.append({
            "source_row": int(row["source_row"]),
            "observation_id": obs_id,
            "exclusion_reason": "conflicting_observation_id",
        })

dedup_df = distinct_df.loc[keep_indices].copy()
print("\nRow count after resolving conflicting observation_id:", len(dedup_df))

# Save working audit output
audit_df = pd.DataFrame(audit_rows, columns=["source_row", "observation_id", "exclusion_reason"])
audit_df.to_csv("data/task03_duplicate_audit.csv", index=False)
print("\nSaved audit file to data/task03_duplicate_audit.csv")
print(audit_df)

# PART C: Important Distinction

sample_space = df["space_id"].iloc[0]
space_rows = df[df["space_id"] == sample_space][["source_row", "observation_id", "space_id", "observed_date", "hour", "occupied_seats"]]

print("\n--- PART C: MULTIPLE OBSERVATIONS FOR SAME space_id ---")
print("Example space_id:", sample_space)
print(space_rows.head(5))
print("Explanation: Same space_id with different observation_id, date, or hour represents separate readings, not duplicates.")
