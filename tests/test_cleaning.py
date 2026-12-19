
# Name: Mujeeb ULLAH
# Roll number: TRN-2026-003058
# Date: 18 December 2026

import pandas as pd

from src.cleaning import (
    convert_date,
    load_data,
    remove_duplicates,
    standardize_text,
    validate_data,
)


def test_load_data(tmp_path):
    sample = pd.DataFrame({"Name": ["Ali", "Ahmed"]})
    file_path = tmp_path / "sample.csv"
    sample.to_csv(file_path, index=False)

    result = load_data(file_path)
    assert len(result) == 2


def test_convert_date():
    df = pd.DataFrame({"DATE": ["01/15/2016", "02/20/2016"]})
    result = convert_date(df)
    assert pd.api.types.is_datetime64_any_dtype(result["DATE"])


def test_standardize_text():
    df = pd.DataFrame({"BOROUGH": [" brooklyn ", " queens "]})
    result = standardize_text(df)
    assert result["BOROUGH"].tolist() == ["BROOKLYN", "QUEENS"]


def test_remove_duplicates():
    df = pd.DataFrame({"ID": [1, 2, 2]})
    result = remove_duplicates(df)
    assert len(result) == 2


def test_validate_data():
    df = pd.DataFrame({
        "UNIQUE KEY": [1, 2],
        "PERSONS INJURED": [0, 1],
        "PERSONS KILLED": [0, 0],
        "DATE": pd.to_datetime(["2016-01-01", "2016-02-01"]),
        "LATITUDE": [40.7, 40.8],
        "LONGITUDE": [-73.9, -73.8]
    })

    result = validate_data(df)

    assert result["duplicate_rows"] == 0
    assert result["missing_unique_keys"] == 0
    assert result["negative_injury_counts"] == 0
    assert result["negative_death_counts"] == 0
    assert result["invalid_dates"] == 0
