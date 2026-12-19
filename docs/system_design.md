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

## 3. Main Technologies

- Python: Main programming language.
- Pandas and NumPy: Data processing and numerical operations.
- SQLite: Local database storage.
- Scikit-learn: Data preprocessing and machine learning.
- Matplotlib and Seaborn: Data visualization.
- Pytest: Automated testing.
- GitHub Actions: Continuous integration and automated testing.
- Joblib: Model saving and loading.

## 4. Important Design Terms

| Term | Meaning |
|---|---|
| ETL | Extract, Transform, Load: processing data before storage. |
| Data Validation | Checking whether data meets expected quality rules. |
| Feature Engineering | Creating useful input variables for machine learning. |
| Data Leakage | Using information during training that would not legitimately be available for prediction. |
| Pipeline | A sequence of connected processing and modeling steps. |
| Indexing | Creating a database structure to help retrieve records efficiently. |
| CI/CD | Automating software checks and delivery processes. |

## 5. Design Trade-offs

- **SQLite vs. PostgreSQL:** SQLite is simple and suitable for this local educational project. PostgreSQL would be more appropriate for a larger system with multiple users and concurrent database access.
- **Batch vs. Real-Time Processing:** The current project processes stored CSV data in batches. Real-time processing would require a different architecture and incoming data source.
- **Model Complexity vs. Performance:** Random Forest achieved the highest F1-score among the three tested models, but its precision remains low. More complex models would need to demonstrate meaningful improvements before adoption.
- **Local Storage vs. Cloud Storage:** Local files are easy to manage for this assignment. Cloud storage could support larger datasets and collaboration.

## 6. Limitations and Future Improvements

The current system is an offline educational and research pipeline. It does not provide real-time predictions or a deployed user interface. The model predicts recorded injury outcomes for reported collisions, not injuries before an accident occurs.

Future improvements could include:
- A web dashboard for data exploration.
- A larger and more representative dataset.
- Improved model evaluation and threshold selection.
- Cloud database integration.
- Model monitoring and automated deployment.