
# Name: Mujeeb ULLAH
# Roll number: TRN-2026-003058
# Date: 18 December 2026

from pathlib import Path

import pandas as pd


def load_data(file_path):
    """Load the original collision dataset."""
    return pd.read_csv(file_path, low_memory=False)


def convert_date(df):
    """Convert DATE into datetime format."""
    df["DATE"] = pd.to_datetime(df["DATE"], errors="coerce")
    return df


def standardize_text(df):
    """Remove extra spaces and standardize text categories."""
    text_columns = df.select_dtypes(include="object").columns

    for column in text_columns:
        df[column] = df[column].str.strip().str.upper()

    return df


def remove_duplicates(df):
    """Remove completely duplicated records."""
    return df.drop_duplicates()



def validate_data(df):
    """Check important data-quality conditions."""

    results = {
        "duplicate_rows": int(df.duplicated().sum()),
        "missing_unique_keys": int(df["UNIQUE KEY"].isna().sum()),
        "duplicate_unique_keys": int(df["UNIQUE KEY"].duplicated().sum()),
        "negative_injury_counts": int(
            (df["PERSONS INJURED"] < 0).sum()
        ),
        "negative_death_counts": int(
            (df["PERSONS KILLED"] < 0).sum()
        ),
        "invalid_dates": int(df["DATE"].isna().sum()),
        "invalid_latitude": int(
            ((df["LATITUDE"] < 40.4) | (df["LATITUDE"] > 41.0)).sum()
        ),
        "invalid_longitude": int(
            ((df["LONGITUDE"] < -74.3) | (df["LONGITUDE"] > -73.6)).sum()
        )
    }

    return results





def generate_quality_report(df, output_file):
    """Generate a data quality report."""

    report = pd.DataFrame({
        "Column": df.columns,
        "Data Type": df.dtypes.astype(str).values,
        "Missing Values": df.isnull().sum().values,
        "Missing Percentage": (
            df.isnull().mean().values * 100
        ).round(2)
    })

    report.to_csv(output_file, index=False)

    print("\nData Quality Report:")
    print(report.to_string(index=False))




if __name__ == "__main__":

    # Find project folders
    project_root = Path(__file__).resolve().parent.parent

    input_file = project_root / "Data" / "Raw" / "database.csv"

    output_dir = project_root / "Data" / "Cleaned"
    output_dir.mkdir(parents=True, exist_ok=True)

    output_file = output_dir / "cleaned_collisions.csv"

    # Load original dataset
    df = load_data(input_file)

    original_rows = len(df)

    # Apply cleaning functions
    df = convert_date(df)
    df = standardize_text(df)
    df = remove_duplicates(df)

    # Validate cleaned dataset
    results = validate_data(df)

    # Save cleaned dataset
    df.to_csv(output_file, index=False)
    generate_quality_report(
    df,
    output_dir / "data_quality_report.csv"
)

    # Display results
    print("Original rows:", original_rows)
    print("Cleaned rows:", len(df))
    print("Validation results:", results)
    print("Cleaned dataset saved at:", output_file)