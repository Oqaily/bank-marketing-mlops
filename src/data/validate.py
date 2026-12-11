
import json

from pathlib import Path
from collections import Counter

import pandas as pd
import pandera.pandas as pa

from src.data.schema import bank_schema
from src.data.ingest import load_data


ROOT_DIR = Path(__file__).resolve().parents[2]
REPORT_PATH = ROOT_DIR / "reports" / "data_quality_report.json"


def validate_schema(df):
    """Validate the dataset against the expected schema."""

    return bank_schema.validate(df, lazy=True)

def generate_quality_report(df):
    """Generate basic data quality statistics."""

    missing_values = df.isnull().sum()

    blank_values = (
        df.select_dtypes(include=["object", "string"])
        .apply(lambda col: col.astype("string").str.strip().eq("").sum())
    )

    unknown_values = (
        df.select_dtypes(include=["object", "string"])
        .apply(lambda col: col.eq("unknown").sum())
    )

    report = {
        "number_of_records": int(len(df)),
        "number_of_columns": int(len(df.columns)),
        "missing_values": {
            key: int(value)
            for key, value in missing_values.items()
        },
        "total_missing_values": int(missing_values.sum()),
        "blank_values": {
            key: int(value)
            for key, value in blank_values.items()
        },
        "total_duplicate_records": int(df.duplicated().sum()),
        "unknown_values": {
            key: int(value)
            for key, value in unknown_values.items()
        }
    }

    return report


def run_validation():
    """Run the complete data validation process."""

    df = load_data()

    print("\nValidating dataset schema...")

    try:
        validate_schema(df)
        print("Schema validation passed!")

    except pa.errors.SchemaErrors as error:
        print("Schema validation failed!")
        print(error.failure_cases.head(20))
        raise

    print("\nGenerating data quality report...")

    report = generate_quality_report(df)

    # Make sure the folder exists.
    REPORT_PATH.parent.mkdir(parents=True, exist_ok=True)

    with open(REPORT_PATH, "w") as file:
        json.dump(report, file, indent=4)

    print("\nData Quality Report")
    print("-------------------")
    print(json.dumps(report, indent=4))

    print(f"\nReport saved to: {REPORT_PATH}")


if __name__ == "__main__":
    run_validation()
