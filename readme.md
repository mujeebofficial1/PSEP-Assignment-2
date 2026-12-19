# NYPD Vehicle Collision Data Analysis and Injury Prediction

## 1. Project Overview

This project analyzes New York City vehicle collision data using Python, Pandas, NumPy, Matplotlib, Seaborn, SQLite, and Scikit-learn.

It includes data cleaning, data quality validation, exploratory data analysis, SQL queries, machine learning model training, and model evaluation.

The machine learning task is to predict whether a reported vehicle collision involved at least one injury.

## 2. Dataset Information

- **Dataset:** NYPD Vehicle Collisions
- **Source:** [Kaggle – NYPD Vehicle Collisions](https://www.kaggle.com/datasets/nypd/vehicle-collisions)
- **Original records:** 477,732
- **Columns:** 29
- **Data period:** January 2015 – February 2017
- **Raw file:** `database.csv`
- **Licence:** CC0: Public Domain
- **Access date:** 19 December 2026

The dataset was collected by the New York Police Department (NYPD) and published through NYC Open Data.

### Dataset Setup

The raw dataset and generated cleaned dataset are excluded from Git because of their large file sizes.

To run this project:

1. Visit the [Kaggle dataset page](https://www.kaggle.com/datasets/nypd/vehicle-collisions).
2. Download the dataset.
3. Extract `database.csv` from the downloaded ZIP file.
4. Create the following folder if it does not exist:

   `Data/Raw/`

5. Place `database.csv` inside that folder.

The expected file location is:

`Data/Raw/database.csv`

Run the cleaning script to generate the cleaned dataset and data quality report before running the analysis, database, and machine learning scripts.

## 3. Project Structure

```text
Assignment 2/
|
|-- .github/
|   |-- workflows/
|       |-- tests.yml
|
|-- Data/
|   |-- Raw/                 (downloaded separately)
|   |-- Cleaned/
|       |-- data_quality_report.csv
|
|-- Notebook/
|   |-- dataset-inspection.ipynb
|
|-- docs/
|   |-- assumptions.md
|   |-- exploration.md
|   |-- model_card.md
|   |-- schema.md
|   |-- system_design.md
|
|-- outputs/
|   |-- figures/
|   |-- reports/
|
|-- sql/
|   |-- social_feed.sql
|
|-- src/
|   |-- __init__.py
|   |-- analysis.py
|   |-- cleaning.py
|   |-- database.py
|   |-- model_training.py
|   |-- social_feed_experiment.py
|   |-- cleaning.ipynb
|
|-- tests/
|   |-- test_cleaning.py
|   |-- test-cleaning.ipynb
|
|-- .gitignore
|-- readme.md
|-- requirements.txt
```

**Note:** Large datasets, generated databases, and trained model files are excluded from the Git repository.

## 4. Technologies Used

- Python 3.10
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- SQLite
- SQLAlchemy
- Joblib
- Pytest
- Jupyter Notebook

## 5. Installation

Install Python 3.10 or a compatible Python version.

Install the required libraries:

```bash
pip install -r requirements.txt
```

## 6. How to Run the Project

Run these commands from the project root directory.

### Step 1: Data Cleaning

```bash
python src/cleaning.py
```

This script:
- Loads the original dataset.
- Converts dates.
- Standardizes text values.
- Removes duplicate records.
- Validates data quality.
- Saves the cleaned dataset and quality report.

### Step 2: Data Analysis

```bash
python src/analysis.py
```

This script:
- Analyzes collisions by borough and year.
- Examines injury occurrence.
- Performs groupby and pivot table analysis.
- Generates visualizations.

### Step 3: SQLite Database

```bash
python src/database.py
```

This script:
- Creates an SQLite database.
- Stores collision records.
- Runs SQL aggregation queries.
- Demonstrates SQL joins.

### Step 4: Machine Learning

```bash
python src/model_training.py
```

This script:
- Creates the injury prediction target.
- Splits data into training and testing sets.
- Trains Logistic Regression, Decision Tree, and Random Forest models.
- Evaluates model performance.
- Performs cross-validation and error analysis.
- Saves the selected model and prediction reports.

### Step 5: Run Tests

```bash
python -m pytest tests/test_cleaning.py -v
```

## 7. Data Quality Results

The original dataset contains 477,732 records.

Key validation results:

- Duplicate rows: 0
- Duplicate unique keys: 0
- Missing unique keys: 0
- Negative injury counts: 0
- Negative death counts: 0
- Invalid dates: 0
- Latitude values outside the screening range: 15
- Longitude values outside the screening range: 23

Missing values were identified and documented. The original dataset was not modified.

## 8. Machine Learning Approach

### Prediction Target

`INJURY_OCCURRED`

- `1`: At least one person was injured.
- `0`: No person was reported injured.

### Models

Three classification algorithms were evaluated:

1. Logistic Regression
2. Decision Tree
3. Random Forest

### Model Comparison

The models were evaluated using accuracy, precision, recall, F1-score, ROC-AUC, and PR-AUC.

| Model | Accuracy | Precision | Recall | F1 Score | ROC-AUC | PR-AUC |
|---|---:|---:|---:|---:|---:|---:|
| Logistic Regression | 0.5309 | 0.2386 | 0.7210 | 0.3586 | 0.6611 | 0.3598 |
| Decision Tree | 0.6125 | 0.2575 | 0.6001 | 0.3603 | 0.6655 | 0.3531 |
| Random Forest | 0.5892 | 0.2566 | 0.6635 | 0.3701 | 0.6811 | 0.3792 |

### Selected Model

Random Forest was selected because it achieved the highest F1-score, ROC-AUC, and PR-AUC among the three evaluated models.

### Cross-Validation

Three-fold cross-validation was performed using a 30,000-record sample of the training data.

| Metric | Mean Score | Standard Deviation |
|---|---:|---:|
| Accuracy | 0.6653 | 0.0155 |
| Precision | 0.2763 | 0.0070 |
| Recall | 0.4973 | 0.0233 |
| F1 Score | 0.3548 | 0.0016 |
| ROC-AUC | 0.6594 | 0.0042 |

### Important Limitations

- The dataset is imbalanced, with approximately 18.19% positive injury cases.
- Model precision is low, meaning many predicted injury cases are false positives.
- The model identifies recorded injury occurrence for reported collisions. It does not predict injuries before a collision happens.
- The results are suitable for educational and research purposes, not direct clinical or operational decision-making.

### Generated Outputs

The project generates:

- Data quality reports.
- Collision analysis charts.
- Borough and year summary reports.
- SQLite database and SQL query results.
- Model comparison results.
- Cross-validation results.
- Error analysis and test predictions.
- A saved Random Forest model.

Generated datasets, databases, and model files are excluded from the Git repository.

### Conclusion

This project demonstrates data cleaning, exploratory data analysis, SQL database operations, machine learning classification, model evaluation, testing, and GitHub Actions automation using the NYPD vehicle collision dataset.