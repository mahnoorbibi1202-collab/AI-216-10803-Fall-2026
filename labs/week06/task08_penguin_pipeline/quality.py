def summarize_missing_values(df):
    return df.isnull().sum()


def count_exact_duplicates(df):
    return df.duplicated().sum()


def count_invalid_measurements(df):
    measurement_columns = [
        "bill_length_mm",
        "bill_depth_mm",
        "flipper_length_mm",
        "body_mass_g"
    ]

    invalid_rows = (
        (df[measurement_columns] <= 0) &
        df[measurement_columns].notnull()
    ).any(axis=1)

    return invalid_rows.sum()
