
import pandas as pd
import pytest
import pandera.pandas as pa

from src.data.schema import bank_schema
from src.data.validate import validate_schema, generate_quality_report


@pytest.fixture
def valid_data():
    """Create a small valid dataset for testing."""

    return pd.DataFrame({
        "age": [35],
        "job": ["management"],
        "marital": ["married"],
        "education": ["tertiary"],
        "default": ["no"],
        "balance": [1500],
        "housing": ["yes"],
        "loan": ["no"],
        "contact": ["cellular"],
        "day": [15],
        "month": ["may"],
        "duration": [200],
        "campaign": [1],
        "pdays": [-1],
        "previous": [0],
        "poutcome": ["unknown"],
        "y": ["yes"]
    })


def test_valid_data_passes_schema(valid_data):
    """Valid data should pass schema validation."""

    result = validate_schema(valid_data)

    assert len(result) == 1


def test_invalid_target_is_rejected(valid_data):
    """Target values other than yes/no should be rejected."""

    valid_data.loc[0, "y"] = "maybe"

    with pytest.raises(pa.errors.SchemaErrors):
        validate_schema(valid_data)


def test_missing_column_is_rejected(valid_data):
    """Missing required columns should be rejected."""

    valid_data.drop(columns=["age"], inplace=True)

    with pytest.raises(pa.errors.SchemaErrors):
        validate_schema(valid_data)


def test_quality_report(valid_data):
    """Quality report should contain expected statistics."""

    report = generate_quality_report(valid_data)

    assert report["number_of_records"] == 1
    assert report["number_of_columns"] == 17
    assert report["total_missing_values"] == 0
    assert report["total_duplicate_records"] == 0
