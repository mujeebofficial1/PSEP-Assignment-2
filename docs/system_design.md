# System Design: Vehicle Collision Analysis and Prediction

## 1. System Overview

This project implements a data processing and machine learning pipeline using the NYPD Vehicle Collisions dataset. It cleans raw data, performs analysis, stores records, trains machine learning models, and generates evaluation reports.

## 2. System Architecture

The system follows this workflow:

1. **Raw Data:** Load the original NYPD collision CSV file.
2. **Data Cleaning:** Handle date conversion, text standardization, duplicate checks, and data validation.
3. **Data Storage:** Save cleaned records as CSV and store them in an SQLite database.
4. **Data Analysis:** Use Pandas and NumPy to calculate statistics and generate visualizations.
5. **Feature Engineering:** Extract date and time features and prepare the target variable.
6. **Model Training:** Apply preprocessing and train Logistic Regression, Decision Tree, and Random Forest models.
7. **Model Evaluation:** Compare models using accuracy, precision, recall, F1-score, ROC-AUC, and PR-AUC.
8. **Model Storage:** Save the selected model using Joblib.
9. **Outputs:** Store predictions, reports, and visualizations.


## 3. System Design Workflow

### Step 1: Understand Requirements

The system should:
- Load the NYPD vehicle collision dataset.
- Clean and validate the records.
- Generate statistical reports and visualizations.
- Train machine learning models.
- Evaluate and save the best-performing model.

### Step 2: Identify Assumptions

The design uses these assumptions:
- The dataset is available as a CSV file.
- The system runs locally on a computer.
- The dataset contains approximately 477,732 records.
- Processing is performed in batches rather than in real time.
- The system is intended for educational and research purposes.


### Step 3: Estimate Capacity

The system processes approximately 477,732 records with 29 original columns.

Capacity considerations include:

- **Data volume:** The original CSV file is approximately 90 MB.
- **Memory:** RAM must be sufficient to load the dataset and perform Pandas transformations and machine learning preprocessing.
- **Storage:** Disk space is required for the original dataset, cleaned CSV, SQLite database, trained models, and generated reports.
- **Processing:** CPU resources are needed for data cleaning, statistical analysis, and model training.
- **Growth:** If the dataset becomes significantly larger, processing can be divided into smaller batches and database storage can be moved to PostgreSQL.

The project uses local batch processing because it is designed for a historical dataset rather than continuous incoming data. Exact hardware requirements depend on the operating system, available memory, and model configuration.


### Step 4: Select the Architecture

A modular Python architecture was selected.

The system separates:
- Data loading and cleaning.
- Database storage.
- Data analysis.
- Feature engineering.
- Model training and evaluation.
- Report and model generation.

This separation makes the project easier to maintain and test.

### Step 5: Select Technologies

Python, Pandas, NumPy, SQLite, and Scikit-learn were selected because they support local data processing, structured storage, and machine learning.

GitHub Actions, Ruff, and Pytest support automated code quality checks and testing.

### Step 6: Evaluate Trade-offs

SQLite provides simple local storage but has limitations for larger multi-user applications.

Batch processing is suitable for historical datasets but does not provide immediate updates.

More advanced infrastructure would increase complexity and operational cost.

### Step 7: Plan Future Improvements

Possible improvements include:
- Deploying a web-based dashboard.
- Moving to PostgreSQL for multi-user access.
- Adding cloud storage.
- Introducing automated data ingestion.
- Monitoring model performance over time.


## 4. Main Technologies

- Python: Main programming language.
- Pandas and NumPy: Data processing and numerical operations.
- SQLite: Local database storage.
- Scikit-learn: Data preprocessing and machine learning.
- Matplotlib and Seaborn: Data visualization.
- Pytest: Automated testing.
- GitHub Actions: Continuous integration and automated testing.
- Joblib: Model saving and loading.


## 5. System Design Glossary

| Term | Meaning | Concrete Example |
|---|---|---|
| Requirements | Features and conditions a system must satisfy. | The collision analysis system must process CSV files and generate reports. |
| Capacity Estimation | Estimating the resources needed to handle data and users. | Processing approximately 477,732 collision records requires sufficient memory and storage. |
| Load Balancing | Distributing incoming requests across multiple servers. | A web dashboard can distribute user requests across two application servers. |
| Caching | Temporarily storing frequently accessed data for faster retrieval. | Store frequently requested collision summaries in memory to reduce database queries. |
| Database Indexing | Creating an additional data structure to improve record retrieval. | An index on user_id helps retrieve posts from followed users in the social feed experiment. |
| Replication | Maintaining copies of data across multiple database servers. | A production database can replicate collision records to a secondary server for availability. |
| Message Queue | Holding tasks or messages until a processing service handles them. | A queue can hold incoming collision records until a background worker processes them. |
| Consistency | Ensuring users receive accurate and up-to-date data. | After a collision record is updated, database queries should return the updated information. |
| Availability | Ensuring a system remains accessible when users need it. | A backup application server can continue serving dashboard requests if the primary server fails. |
| SQL vs. NoSQL | Choosing between relational databases and non-relational data storage. | SQLite or PostgreSQL can store structured collision records, while a document database may suit flexible JSON records. |


## 6. Design Trade-offs

- **SQLite vs. PostgreSQL:** SQLite is simple and suitable for this local educational project. PostgreSQL would be more appropriate for a larger system with multiple users and concurrent database access.
- **Batch vs. Real-Time Processing:** The current project processes stored CSV data in batches. Real-time processing would require a different architecture and incoming data source.
- **Model Complexity vs. Performance:** Random Forest achieved the highest F1-score among the three tested models, but its precision remains low. More complex models would need to demonstrate meaningful improvements before adoption.
- **Local Storage vs. Cloud Storage:** Local files are easy to manage for this assignment. Cloud storage could support larger datasets and collaboration.

## 7. Limitations and Future Improvements

The current system is an offline educational and research pipeline. It does not provide real-time predictions or a deployed user interface. The model predicts recorded injury outcomes for reported collisions, not injuries before an accident occurs.

Future improvements could include:
- A web dashboard for data exploration.
- A larger and more representative dataset.
- Improved model evaluation and threshold selection.
- Cloud database integration.
- Model monitoring and automated deployment.


### Design Trade-off: SQLite vs. PostgreSQL

SQLite was selected because this project runs locally and does not require multiple users to access the database simultaneously. It is simple to configure and suitable for the current dataset. However, PostgreSQL would be a better choice for a larger production system that requires concurrent access, stronger server-based database management, and scalability. Therefore, SQLite reduces complexity for this project, while PostgreSQL offers more capabilities for future expansion.
