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

The original dataset is stored in `Data/Raw/`. The raw data is preserved, and the cleaned dataset is saved separately.

**Dataset licence:** Check the licence shown on the original Kaggle dataset page before redistributing the dataset.

## 3. Project Structure

```text
Assignment 2/
│
├── Data/
│   ├── Raw/
│   │   └── database.csv
│   └── Cleaned/
│       ├── cleaned_collisions.csv
│       ├── data_quality_report.csv
│       └── collisions.db
│
├── src/
│   ├── cleaning.py
│   ├── analysis.py
│   ├── database.py
│   └── model_training.py
│
├── tests/
│   └── test_cleaning.py
│
├── outputs/
│   ├── figures/
│   └── reports/
│
├── models/
│   └── best_model.joblib
│
├── docs/
│   ├── schema.md
│   ├── assumptions.md
│   ├── exploration.md
│   └── model_card.md
│
├── requirements.txt
└── readme.md
```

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

| Model | Accuracy | Precision | Recall | F1 Score | ROC-AUC |
|---|---:|---:|---:|---:|---:|
| Logistic Regression | 0.5309 | 0.2386 | 0.7210 | 0.3586 | 0.6611 |
| Decision Tree | 0.6125 | 0.2575 | 0.6001 | 0.3603 | 0.6655 |
| Random Forest | 0.5892 | 0.2566 |