
# Name: Mujeeb ULLAH
# Roll number: TRN-2026-003058
# Date: 19 December 2026

import sqlite3
import time
from datetime import datetime, timedelta
from pathlib import Path

project_root = Path(__file__).resolve().parent.parent

sql_file = project_root / "sql" / "social_feed.sql"
database_file = project_root / "Data" / "Cleaned" / "social_feed.db"

database_file.parent.mkdir(parents=True, exist_ok=True)

connection = sqlite3.connect(database_file)
cursor = connection.cursor()

# Create tables and insert sample data
sql_script = sql_file.read_text(encoding="utf-8")
cursor.executescript(sql_script)

# Add more follow relationships for user 101
cursor.executemany(
    """
    INSERT OR IGNORE INTO follows (follower_id, followee_id)
    VALUES (101, ?)
    """,
    [(user_id,) for user_id in range(1, 11)],
)

# Generate additional posts for the experiment
base_date = datetime(2026, 1, 1)

posts = [
    (
        post_id,
        (post_id % 100) + 1,
        f"Sample post number {post_id}",
        (base_date + timedelta(minutes=post_id)).strftime(
            "%Y-%m-%d %H:%M:%S"
        ),
        post_id % 100,
    )
    for post_id in range(6, 20006)
]

cursor.executemany(
    """
    INSERT OR IGNORE INTO social_feed
    (post_id, user_id, content, created_at, likes)
    VALUES (?, ?, ?, ?, ?)
    """,
    posts,
)

connection.commit()

# Feed query: posts from followed users, newest first
query = """
SELECT p.post_id, p.user_id, p.content, p.created_at, p.likes
FROM follows AS f
JOIN social_feed AS p
    ON p.user_id = f.followee_id
WHERE f.follower_id = 101
ORDER BY p.created_at DESC
"""

# Remove indexes before the first experiment
cursor.execute("DROP INDEX IF EXISTS idx_social_feed_user_id")
cursor.execute("DROP INDEX IF EXISTS idx_social_feed_user_created")
connection.commit()

# Measure query performance before indexing
start_time = time.perf_counter()

for _ in range(10):
    cursor.execute(query)
    before_results = cursor.fetchall()

before_time = (time.perf_counter() - start_time) / 10

print("Posts found:", len(before_results))
print("\nExecution plan before indexing:")

cursor.execute("EXPLAIN QUERY PLAN " + query)
for row in cursor.fetchall():
    print(row)

# Create composite index
cursor.execute(
    """
    CREATE INDEX idx_social_feed_user_created
    ON social_feed(user_id, created_at DESC)
    """
)
connection.commit()

# Measure query performance after indexing
start_time = time.perf_counter()

for _ in range(10):
    cursor.execute(query)
    after_results = cursor.fetchall()

after_time = (time.perf_counter() - start_time) / 10

print("\nExecution plan after indexing:")

cursor.execute("EXPLAIN QUERY PLAN " + query)
for row in cursor.fetchall():
    print(row)

# Compare performance
print("\nPerformance comparison:")
print(f"Before indexing: {before_time:.6f} seconds")
print(f"After indexing:  {after_time:.6f} seconds")

connection.close()
