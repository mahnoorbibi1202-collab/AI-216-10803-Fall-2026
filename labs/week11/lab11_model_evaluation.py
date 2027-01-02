
from pathlib import Path
import pandas as pd

DATA_PATH = Path(__file__).parent / "data" / "Lab11_equipment_inspections.csv"

TARGET = "needs_inspection"
ID_COLUMN = "record_id"


def load_and_audit_data():

    # Load dataset
    data = pd.read_csv(DATA_PATH)

    # Dataset shape
    print("\nDataset Shape:")
    print(data.shape)

    # First five rows
    print("\nFirst Five Rows:")
    print(data.head())

    # Column names and data types
    print("\nData Types:")
    print(data.dtypes)

    # Missing values
    print("\nMissing Values:")
    print(data.isnull().sum())

    # Target class counts
    print("\nTarget Class Counts:")
    print(data[TARGET].value_counts().sort_index())

    # Target percentages
    print("\nTarget Percentages:")
    print(data[TARGET].value_counts(normalize=True).sort_index() * 100)

    # Numeric features
    numeric_features = data.drop(
        columns=[TARGET, ID_COLUMN]
    ).select_dtypes(include="number").columns.tolist()

    print("\nNumeric Features:")
    print(numeric_features)

    # Categorical features
    categorical_features = data.drop(
        columns=[TARGET, ID_COLUMN]
    ).select_dtypes(include=["object", "category"]).columns.tolist()

    print("\nCategorical Features:")
    print(categorical_features)

    # Separate X and y
    X = data.drop(columns=[TARGET, ID_COLUMN])
    y = data[TARGET]

    print("\nX Shape:", X.shape)
    print("y Shape:", y.shape)

    return X, y


if __name__ == "__main__":
    X, y = load_and_audit_data()

