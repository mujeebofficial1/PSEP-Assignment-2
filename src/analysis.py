
# Name: Mujeeb ULLAH
# Roll number: TRN-2026-003058
# Date: 18 December 2026

from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

# Find project folders
project_root = Path(__file__).resolve().parent.parent

input_file = project_root / "Data" / "Cleaned" / "cleaned_collisions.csv"

# Load cleaned dataset
df = pd.read_csv(input_file, low_memory=False)

# Convert DATE into datetime
df["DATE"] = pd.to_datetime(df["DATE"], errors="coerce")

# NumPy operation 1: Create injury indicator
df["INJURY_OCCURRED"] = np.where(
    df["PERSONS INJURED"] > 0, 1, 0
)

# NumPy operation 2: Identify weekends
df["IS_WEEKEND"] = np.where(
    df["DATE"].dt.dayofweek >= 5, 1, 0
)

# Basic analysis
print("\nTotal collision records:", len(df))

print("\nCollisions by borough:")
print(df["BOROUGH"].value_counts(dropna=False))

print("\nInjury occurrence:")
print(df["INJURY_OCCURRED"].value_counts())

print("\nWeekend vs weekday collisions:")
print(df["IS_WEEKEND"].value_counts())

print("\nCollisions by year:")
print(df["DATE"].dt.year.value_counts().sort_index())

print("\nTop 10 contributing factors:")
print(df["VEHICLE 1 FACTOR"].value_counts().head(10))



# Create output folders
figures_dir = project_root / "outputs" / "figures"
figures_dir.mkdir(parents=True, exist_ok=True)

# Visualization 1: Collisions by borough
borough_counts = df["BOROUGH"].fillna("UNKNOWN").value_counts()

plt.figure(figsize=(10, 6))
borough_counts.plot(kind="bar")
plt.title("Vehicle Collisions by Borough")
plt.xlabel("Borough")
plt.ylabel("Number of Collisions")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig(figures_dir / "collisions_by_borough.png")
plt.close()

# Visualization 2: Collisions by year
year_counts = df["DATE"].dt.year.value_counts().sort_index()

plt.figure(figsize=(8, 5))
year_counts.plot(kind="line", marker="o")
plt.title("Vehicle Collisions by Year")
plt.xlabel("Year")
plt.ylabel("Number of Collisions")
plt.grid(True)
plt.tight_layout()
plt.savefig(figures_dir / "collisions_by_year.png")
plt.close()

# Visualization 3: Top 10 contributing factors
factor_counts = df["VEHICLE 1 FACTOR"].value_counts().head(10)

plt.figure(figsize=(11, 6))
factor_counts.plot(kind="barh")
plt.title("Top 10 Vehicle Collision Contributing Factors")
plt.xlabel("Number of Collisions")
plt.ylabel("Contributing Factor")
plt.gca().invert_yaxis()
plt.tight_layout()
plt.savefig(figures_dir / "top_contributing_factors.png")
plt.close()

print("\nThree visualizations saved successfully.")






# Pandas GroupBy and Aggregation
df["YEAR"] = df["DATE"].dt.year

df["BOROUGH_ANALYSIS"] = df["BOROUGH"].fillna("UNKNOWN")

borough_summary = df.groupby("BOROUGH_ANALYSIS").agg(
    total_collisions=("UNIQUE KEY", "count"),
    injury_collisions=("INJURY_OCCURRED", "sum"),
    average_injury_rate=("INJURY_OCCURRED", "mean")
)

borough_summary["average_injury_rate"] = (
    borough_summary["average_injury_rate"] * 100
).round(2)

print("\nPandas GroupBy Aggregation:")
print(borough_summary)

# Pandas Pivot Table
pivot_summary = pd.pivot_table(
    df,
    index="BOROUGH_ANALYSIS",
    columns="YEAR",
    values="UNIQUE KEY",
    aggfunc="count",
    fill_value=0
)

print("\nCollision Pivot Table by Borough and Year:")
print(pivot_summary)

# Save reports
reports_dir = project_root / "outputs" / "reports"
reports_dir.mkdir(parents=True, exist_ok=True)

borough_summary.to_csv(
    reports_dir / "borough_summary.csv"
)

pivot_summary.to_csv(
    reports_dir / "borough_year_pivot.csv"
)

print("\nPandas reports saved successfully.")
