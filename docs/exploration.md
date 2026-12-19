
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

Git can be used to track project changes and maintain code history.

GitHub Actions can automate testing whenever new code is pushed to the repository.

## 5. System Design

The project follows a modular structure:

- Data: Stores raw and cleaned datasets.
- Source: Contains Python processing scripts.
- Tests: Contains automated unit tests.
- Outputs: Stores reports and visualizations.
- Models: Stores trained machine learning models.
- Docs: Contains project documentation.

## 6. Future Improvements

- Develop a machine learning prediction pipeline.
- Add automated testing through GitHub Actions.
- Improve data validation.
- Build a dashboard for collision analysis.



## 7. SQL Indexing Experiment

A sample social feed table was created using SQLite.

The table contains:
- Post ID
- User ID
- Post content
- Creation date
- Number of likes

A query was used to retrieve posts belonging to a specific user.

### Before Indexing
SQLite used a full table scan:

`SCAN TABLE social_feed`

Execution time: approximately 0.000050 seconds.

### After Indexing
An index was created on the `user_id` column.

SQLite used the index:

`SEARCH TABLE social_feed USING INDEX idx_social_feed_user_id`

Execution time: approximately 0.000211 seconds.

### Observation

The execution plan confirms that indexing changed the query from a full table scan to an indexed search.

However, the indexed query was slower in this experiment because the table contained only five records. Indexing benefits are more meaningful with larger datasets.

## 8. GitHub Actions Automation

GitHub Actions was configured for automated testing.

The workflow is stored at:

`.github/workflows/tests.yml`

It performs the following tasks:

- Checks out the project repository.
- Sets up Python 3.10.
- Installs project dependencies.
- Runs automated tests using Pytest.
- Executes when code is pushed or a pull request is opened.

This helps identify errors automatically when project code changes.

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