import json
from pathlib import Path

from audit import audit_dataframe, load_raw_csv
from explore import build_imputed_feature_table, explore_dataframe
from preprocess import preprocess_dataframe


def find_raw_csv(week_dir: Path) -> Path:
    candidates = [
        week_dir / "data" / "study_space_observations.csv",
        week_dir / "data" / "raw_observations.csv",
    ]
    for p in candidates:
        if p.exists():
            return p

    data_dir = week_dir / "data"
    if data_dir.exists():
        csv_files = sorted(data_dir.glob("*.csv"))
        for f in csv_files:
            if "valid" not in f.name.lower() and "excluded" not in f.name.lower():
                return f
        if csv_files:
            return csv_files[0]

    raise FileNotFoundError(f"No raw CSV found under {data_dir}")


def run_pipeline(week_dir: Path) -> dict:
    raw_csv_path = find_raw_csv(week_dir)
    raw_df = load_raw_csv(raw_csv_path)

    audit_summary = audit_dataframe(raw_df)
    valid_df, excluded_df, prep_summary = preprocess_dataframe(raw_df)

    outputs_dir = week_dir / "outputs"
    outputs_dir.mkdir(parents=True, exist_ok=True)

    valid_path = outputs_dir / "valid_observations.csv"
    excluded_path = outputs_dir / "excluded_rows.csv"
    valid_df.to_csv(valid_path, index=False)
    excluded_df.to_csv(excluded_path, index=False)

    explore_summary = explore_dataframe(valid_df, outputs_dir)

    # Separate optional imputed table (never overwrite valid_observations.csv)
    imputed_df = build_imputed_feature_table(valid_df)
    imputed_path = outputs_dir / "imputed_features.csv"
    imputed_df.to_csv(imputed_path, index=False)

    missing_noise_valid = int(valid_df["noise_was_missing"].sum()) if "noise_was_missing" in valid_df.columns else 0
    missing_temp_valid = int(valid_df["temperature_was_missing"].sum()) if "temperature_was_missing" in valid_df.columns else 0

    quality_report = {
        "source_file": str(raw_csv_path.relative_to(week_dir)),
        "source_rows": int(audit_summary["source_rows"]),
        "source_columns": int(audit_summary["source_columns"]),
        "exact_duplicate_rows": int(audit_summary["exact_duplicate_rows"]),
        "exact_duplicate_excluded": int(prep_summary["exact_duplicate_excluded"]),
        "conflicting_id_rows": int(prep_summary["conflicting_id_excluded"]),
        "invalid_unique_rows": int(prep_summary["invalid_excluded"]),
        "total_excluded_rows": int(prep_summary["total_excluded"]),
        "valid_unique_rows": int(prep_summary["valid_unique_rows"]),
        "missing_noise_valid_before_fill": missing_noise_valid,
        "missing_temperature_valid_before_fill": missing_temp_valid,
        "outlier_flags_occupancy_ratio": int(explore_summary["outlier_flags_occupancy_ratio"]),
        "policy_notes": (
            "Audited raw CSV first; kept first occurrence of exact duplicates and conflicting IDs; "
            "excluded invalid ranges/capacities; preserved missingness flags; "
            "saved imputed table separately."
        ),
    }

    report_path = outputs_dir / "quality_report.json"
    with open(report_path, "w", encoding="utf-8") as f:
        json.dump(quality_report, f, indent=2)

    return quality_report


def main() -> None:
    week_dir = Path(__file__).resolve().parent.parent
    report_1 = run_pipeline(week_dir)
    report_2 = run_pipeline(week_dir)

    assert report_1["valid_unique_rows"] == report_2["valid_unique_rows"]
    assert report_1["total_excluded_rows"] == report_2["total_excluded_rows"]

    print("Task 8 pipeline completed (rerun verified).")
    print(json.dumps(report_1, indent=2))


if __name__ == "__main__":
    main()
