from pathlib import Path
import pandas as pd

from quality import (
    summarize_missing_values,
    count_exact_duplicates,
    count_invalid_measurements
)

from transform import (
    prepare_feature_table,
    summarize_by_species
)


def main():

    # Find Week 6 folder
    week06_folder = Path(__file__).resolve().parents[1]

    # Read original dataset
    data_file = week06_folder / "data" / "penguins.csv"
    df = pd.read_csv(data_file)

    print("===== ORIGINAL DATASET =====")
    print("Original Shape:", df.shape)

    # Quality audit
    print("\n===== DATA QUALITY AUDIT =====")
    print("Missing Values:")
    print(summarize_missing_values(df))

    print("\nExact Duplicates:")
    print(count_exact_duplicates(df))

    print("\nInvalid Measurements:")
    print(count_invalid_measurements(df))

    # Prepare feature table
    features = prepare_feature_table(df)

    print("\n===== PREPARED FEATURE TABLE =====")
    print("New Shape:", features.shape)
    print(features.head())

    # Species summary
    summary = summarize_by_species(features)

    print("\n===== SPECIES SUMMARY =====")
    print(summary)

    # Create output folder
    output_folder = week06_folder / "outputs"
    output_folder.mkdir(parents=True, exist_ok=True)

    # Save CSV files
    features_file = output_folder / "penguins_features.csv"
    summary_file = output_folder / "species_summary.csv"

    features.to_csv(features_file, index=False)
    summary.to_csv(summary_file, index=False)

    # Verify saved files
    saved_features = pd.read_csv(features_file)
    saved_summary = pd.read_csv(summary_file)

    print("\n===== FILE VERIFICATION =====")
    print("Features columns:", list(saved_features.columns))
    print("Summary columns:", list(saved_summary.columns))

    print("\nTask 8 Completed Successfully!")


if __name__ == "__main__":
    main()
