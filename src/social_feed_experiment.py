# Name: Mujeeb ULLAH
# Roll number: TRN-2026-003058
# Date: 19 December 2026

import sqlite3
import time
from pathlib import Path

project_root = Path(__file__).resolve().parent.parent

sql_file = project_root / "sql" / "social_feed.sql"
database_file = project_root / "Data" / "Cleaned" / "social_feed.db"

database_file.parent.mkdir(parents=True, exist_ok=True)

connection = sqlite3.connect(database_file)
cursor = connection.cursor()

# Execute SQL file
sql_script = sql_file.read_text(encoding="utf-8")
cursor.executescript(sql_script)
connection.commit()

query = "SELECT * FROM social_feed WHERE user_id = 101"

# Remove existing index for the first experiment
cursor.execute("DROP INDEX IF EXISTS idx_social_feed_user_id")

# Measure query time before indexing
start_time = time.perf_counter()
cursor.execute(query)
before_results = cursor.fetchall()
before_time = time.perf_counter() - start_time

print("Posts found:", len(before_results))
print("\nExecution plan before indexing:")

cursor.execute("EXPLAIN QUERY PLAN " + query)
for row in cursor.fetchall():
    print(row)

# Create index
cursor.execute("""
    CREATE INDEX idx_social_feed_user_id
    ON social_feed(user_id)
""")
connection.commit()

# Measure query time after indexing
start_time = time.perf_counter()
cursor.execute(query)
after_results = cursor.fetchall()
after_time = time.perf_counter() - start_time

print("\nExecution plan after indexing:")

cursor.execute("EXPLAIN QUERY PLAN " + query)
for row in cursor.fetchall():
    print(row)

print("\nPerformance comparison:")
print("Before indexing:", before_time)
print("After indexing:", after_time)

connection.close()