
# Name: Mujeeb ULLAH
# Roll number: TRN-2026-003058
# Date: 18 December 2026

import sqlite3
from pathlib import Path

import pandas as pd

# Find project folders
project_root = Path(__file__).resolve().parent.parent

input_file = project_root / "Data" / "Cleaned" / "cleaned_collisions.csv"
database_file = project_root / "Data" / "Cleaned" / "collisions.db"

# Load cleaned dataset
df = pd.read_csv(input_file, low_memory=False)

# Create SQLite database
connection = sqlite3.connect(database_file)

# Store data in SQLite table
df.to_sql("collisions", connection, if_exists="replace", index=False)

print("Dataset successfully stored in SQLite.")

# SQL query: Count collisions by borough
query = """
SELECT
    BOROUGH,
    COUNT(*) AS total_collisions,
    SUM(CASE WHEN "PERSONS INJURED" > 0 THEN 1 ELSE 0 END) AS injury_collisions
FROM collisions
GROUP BY BOROUGH
ORDER BY total_collisions DESC;
"""

result = pd.read_sql_query(query, connection)

print("\nCollision summary by borough:")
print(result)

# SQL query: Count collisions by year
query_year = """
SELECT
    SUBSTR(DATE, 1, 4) AS year,
    COUNT(*) AS total_collisions
FROM collisions
GROUP BY year
ORDER BY year;
"""

year_result = pd.read_sql_query(query_year, connection)

print("\nCollision summary by year:")
print(year_result)




# SQL JOIN example

# Create a borough summary table
connection.execute("""
CREATE TABLE IF NOT EXISTS borough_summary AS
SELECT
    BOROUGH,
    COUNT(*) AS total_collisions
FROM collisions
GROUP BY BOROUGH;
""")

# Join collision records with borough summary
join_query = """
SELECT
    c.BOROUGH,
    c."UNIQUE KEY",
    c."PERSONS INJURED",
    b.total_collisions
FROM collisions AS c
INNER JOIN borough_summary AS b
ON c.BOROUGH = b.BOROUGH
LIMIT 10;
"""

join_result = pd.read_sql_query(join_query, connection)

print("\nSQL JOIN Results:")
print(join_result)

connection.close()

print("\nSQLite database saved at:", database_file)



