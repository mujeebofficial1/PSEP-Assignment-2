
# Engineering Exploration

## 1. Database and SQL

SQLite was used to store the cleaned NYPD vehicle collision dataset.

The following SQL operations were performed:

- Grouping collision records by borough.
- Counting total collisions.
- Counting collisions involving injuries.
- Grouping collision records by year.

The database is saved as:

Data/Cleaned/collisions.db

## 2. Data Processing

Python and Pandas were used for data cleaning and analysis.

NumPy was used for vectorized operations, including:

- Creating a binary injury indicator.
- Identifying weekend collisions.

## 3. Testing

Pytest was used to test the cleaning functions.

Five unit tests were successfully executed.


## 4. Automation and Version Control

Git was used to track project changes and maintain code history.

GitHub Actions automates code quality checks and testing whenever code is pushed or a pull request is opened.

The CI workflow runs:

- Ruff for Python code quality checks.
- Pytest for automated unit testing.

A Pull Request template and Code Review Checklist were also added to support code reviews.


## 5. System Design

The project follows a modular structure:

- Data: Stores raw and cleaned datasets.
- src: Contains Python processing scripts.
- Tests: Contains automated unit tests.
- Outputs: Stores reports and visualizations.
- Models: Stores trained machine learning models.
- Docs: Contains project documentation.


## 6. Future Improvements

- Improve data validation and error handling.
- Develop an interactive dashboard for collision analysis.
- Explore more advanced machine learning models.
- Improve model performance and evaluate additional features.
- Consider PostgreSQL and real-time processing for larger-scale applications.





## 7. SQL Indexing Experiment

A social media feed experiment was implemented using SQLite and Python.

The database contains:
- A `social_feed` table containing posts, authors, creation dates, and likes.
- A `follows` table containing follower and followed-user relationships.
- Five initial sample posts and 20,000 additional generated posts.

The feed query retrieves posts written by users followed by user 101 and sorts them by creation date, newest first.

### Before Indexing

The query was executed without a composite index.

SQLite's execution plan showed:

`SCAN TABLE social_feed AS p`

This means SQLite scanned the posts table to find matching posts.

Average execution time over 10 runs:

`0.009289 seconds`

### After Indexing

A composite index was created:

`CREATE INDEX idx_social_feed_user_created ON social_feed(user_id, created_at DESC);`

SQLite's execution plan showed:

`SEARCH TABLE social_feed AS p USING INDEX idx_social_feed_user_created (user_id=?)`

This means SQLite used the index to find posts from followed users instead of scanning the entire posts table.

Average execution time over 10 runs:

`0.007722 seconds`

### Observation

The query returned 2,003 posts in both experiments.

The indexed query was approximately 16.9% faster in this particular test.

However, SQLite still used a temporary B-tree for the final ordering operation. This means the composite index improved post retrieval but did not eliminate sorting across multiple followed users.

These timings are specific to this experiment. Actual performance depends on dataset size, hardware, query structure, and database conditions.

### Feed Precomputation

At a larger scale, a platform may precompute feeds for users and store candidate posts in a feed cache.

This can make feed reads faster, especially for users who frequently open their feeds. However, it increases storage requirements and write operations. It can also introduce delays before new posts appear.

A platform should consider precomputation when feed reads are frequent and the cost of generating feeds at read time becomes too high.



## 8. GitHub Actions Automation

GitHub Actions was configured to automate code quality checks and testing.

The workflow is stored at:

`.github/workflows/ci.yml`

It runs automatically when code is pushed or a pull request is opened.

The workflow performs these tasks:

- Checks out the project repository.
- Sets up Python 3.10.
- Installs project dependencies.
- Runs Ruff to check code quality and formatting rules.
- Runs automated tests using Pytest.

The workflow successfully completed on GitHub Actions, confirming that the automated checks passed.

A Pull Request template and Code Review Checklist were also added to support consistent code reviews.


## 9. System Design and Trade-offs

A separate system design document was created:

`docs/system_design.md`

It explains:

- System architecture and workflow.
- Main technologies.
- Important software engineering terms.
- Design trade-offs.
- System limitations and future improvements.

The project uses SQLite for local database storage and a batch-processing approach. PostgreSQL and real-time processing could be considered for a larger production system.

### Design Trade-off: SQLite vs. PostgreSQL

SQLite was selected because this project runs locally and does not require multiple users to access the database simultaneously. It is simple to configure and suitable for the current dataset. However, PostgreSQL would be a better choice for a larger production system that requires concurrent access, stronger server-based database management, and scalability. Therefore, SQLite reduces complexity for this project, while PostgreSQL offers more capabilities for future expansion.



## 10. Sources

- SQLite Documentation - EXPLAIN QUERY PLAN: https://www.sqlite.org/eqp.html
- SQLite Documentation - Query Planning: https://www.sqlite.org/queryplanner.html
- GitHub Documentation – GitHub Actions: https://docs.github.com/en/actions
- PostgreSQL Documentation: https://www.postgresql.org/docs/
- NYPD Vehicle Collisions Dataset: https://www.kaggle.com/datasets/nypd/vehicle-collisions