
from pathlib import Path
import pandas as pd

# Project root directory
ROOT_DIR = Path(__file__).resolve().parents[2]

# Dataset location
DATA_PATH = ROOT_DIR / "data" / "raw" / "bank" / "bank-full.csv"

def load_data():
    """Load the raw bank marketing dataset."""

    if not DATA_PATH.exists():
        raise FileNotFoundError(
            f"Dataset not found: {DATA_PATH}"
        )

    df = pd.read_csv(DATA_PATH, sep=";")

    print("Dataset loaded successfully!")
    print(f"Number of records: {len(df)}")
    print(f"Number of columns: {len(df.columns)}")

    return df


if __name__ == "__main__":
    data = load_data()
    print(data.head())