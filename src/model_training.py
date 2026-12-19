
# Name: Mujeeb ULLAH
# Roll number: TRN-2026-003058
# Date: 18 December 2026

from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (
    accuracy_score,
    average_precision_score,
    classification_report,
    confusion_matrix,
    f1_score,
    precision_score,
    recall_score,
    roc_auc_score,
)
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

# Find project folders
project_root = Path(__file__).resolve().parent.parent

input_file = (
    project_root / "Data" / "Cleaned" / "cleaned_collisions.csv"
)

# Load cleaned dataset
df = pd.read_csv(input_file, low_memory=False)

# Create target variable
df["INJURY_OCCURRED"] = (
    df["PERSONS INJURED"] > 0
).astype(int)

# Select input features
feature_columns = [
    "DATE",
    "TIME",
    "BOROUGH",
    "ZIP CODE",
    "LATITUDE",
    "LONGITUDE",
    "ON STREET NAME",
    "CROSS STREET NAME",
    "OFF STREET NAME",
    "VEHICLE 1 TYPE",
    "VEHICLE 2 TYPE"
]


# Extract useful features from date
df["DATE"] = pd.to_datetime(df["DATE"], errors="coerce")

df["YEAR"] = df["DATE"].dt.year
df["MONTH"] = df["DATE"].dt.month
df["DAY_OF_WEEK"] = df["DATE"].dt.dayofweek

# Extract hour from collision time
df["HOUR"] = pd.to_datetime(
    df["TIME"], format="%H:%M", errors="coerce"
).dt.hour

# Select input features
feature_columns = [
    "YEAR",
    "MONTH",
    "DAY_OF_WEEK",
    "HOUR",
    "BOROUGH",
    "ZIP CODE",
    "LATITUDE",
    "LONGITUDE",
    "VEHICLE 1 TYPE",
    "VEHICLE 2 TYPE"
]

X = df[feature_columns]
y = df["INJURY_OCCURRED"]


# Split dataset into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y
)

# Display dataset information
print("Total records:", len(df))
print("Training records:", len(X_train))
print("Testing records:", len(X_test))

print("\nTarget distribution:")
print(y.value_counts())

print("\nTarget percentages:")
print((y.value_counts(normalize=True) * 100).round(2))

print("\nTraining target distribution:")
print(y_train.value_counts())

print("\nTesting target distribution:")
print(y_test.value_counts())

print("\nSelected input features:")
print(feature_columns)

print("\nDataset splitting completed successfully.")




# Identify numerical and categorical features
numeric_features = [
    "YEAR",
    "MONTH",
    "DAY_OF_WEEK",
    "HOUR",
    "ZIP CODE",
    "LATITUDE",
    "LONGITUDE"
]

categorical_features = [
    "BOROUGH",
    "VEHICLE 1 TYPE",
    "VEHICLE 2 TYPE"
]

# Numerical preprocessing
numeric_transformer = Pipeline(steps=[
    ("imputer", SimpleImputer(strategy="median")),
    ("scaler", StandardScaler())
])

# Categorical preprocessing
categorical_transformer = Pipeline(steps=[
    ("imputer", SimpleImputer(strategy="most_frequent")),
    ("encoder", OneHotEncoder(handle_unknown="ignore"))
])

# Combine preprocessing
preprocessor = ColumnTransformer(transformers=[
    ("num", numeric_transformer, numeric_features),
    ("cat", categorical_transformer, categorical_features)
])

# Build Logistic Regression pipeline
baseline_model = Pipeline(steps=[
    ("preprocessor", preprocessor),
    ("classifier", LogisticRegression(
        max_iter=1000,
        class_weight="balanced",
        random_state=42
    ))
])

# Train model
print("\nTraining Logistic Regression...")
baseline_model.fit(X_train, y_train)

# Predictions
y_pred = baseline_model.predict(X_test)
y_prob = baseline_model.predict_proba(X_test)[:, 1]

# Evaluate model
print("\nLogistic Regression Results")
print("Accuracy:", round(accuracy_score(y_test, y_pred), 4))
print("Precision:", round(precision_score(y_test, y_pred), 4))
print("Recall:", round(recall_score(y_test, y_pred), 4))
print("F1 Score:", round(f1_score(y_test, y_pred), 4))
print("ROC-AUC:", round(roc_auc_score(y_test, y_prob), 4))
print("PR-AUC:", round(average_precision_score(y_test, y_prob), 4))

print("\nConfusion Matrix:")
print(confusion_matrix(y_test, y_pred))

print("\nClassification Report:")
print(classification_report(y_test, y_pred))



# Save baseline model results

import json

results_dir = project_root / "outputs" / "reports"
results_dir.mkdir(parents=True, exist_ok=True)

baseline_results = {
    "Model": "Logistic Regression",
    "Accuracy": round(accuracy_score(y_test, y_pred), 4),
    "Precision": round(precision_score(y_test, y_pred), 4),
    "Recall": round(recall_score(y_test, y_pred), 4),
    "F1 Score": round(f1_score(y_test, y_pred), 4),
    "ROC-AUC": round(roc_auc_score(y_test, y_prob), 4),
    "PR-AUC": round(average_precision_score(y_test, y_prob), 4)
}

with open(results_dir / "baseline_results.json", "w") as file:
    json.dump(baseline_results, file, indent=4)

print("\nBaseline results saved successfully.")



from sklearn.tree import DecisionTreeClassifier

# Train Decision Tree model

decision_tree_pipeline = Pipeline(steps=[
    ("preprocessor", preprocessor),
    ("classifier", DecisionTreeClassifier(
        max_depth=12,
        class_weight="balanced",
        random_state=42
    ))
])

print("\nTraining Decision Tree...")

decision_tree_pipeline.fit(X_train, y_train)

dt_pred = decision_tree_pipeline.predict(X_test)
dt_prob = decision_tree_pipeline.predict_proba(X_test)[:, 1]

print("\nDecision Tree Results")
print("Accuracy:", round(accuracy_score(y_test, dt_pred), 4))
print("Precision:", round(precision_score(y_test, dt_pred), 4))
print("Recall:", round(recall_score(y_test, dt_pred), 4))
print("F1 Score:", round(f1_score(y_test, dt_pred), 4))
print("ROC-AUC:", round(roc_auc_score(y_test, dt_prob), 4))
print("PR-AUC:", round(average_precision_score(y_test, dt_prob), 4))



from sklearn.ensemble import RandomForestClassifier

# Train Random Forest model

random_forest_pipeline = Pipeline(steps=[
    ("preprocessor", preprocessor),
    ("classifier", RandomForestClassifier(
        n_estimators=100,
        max_depth=15,
        min_samples_leaf=5,
        class_weight="balanced_subsample",
        n_jobs=-1,
        random_state=42
    ))
])

print("\nTraining Random Forest...")

random_forest_pipeline.fit(X_train, y_train)

rf_pred = random_forest_pipeline.predict(X_test)
rf_prob = random_forest_pipeline.predict_proba(X_test)[:, 1]

print("\nRandom Forest Results")
print("Accuracy:", round(accuracy_score(y_test, rf_pred), 4))
print("Precision:", round(precision_score(y_test, rf_pred), 4))
print("Recall:", round(recall_score(y_test, rf_pred), 4))
print("F1 Score:", round(f1_score(y_test, rf_pred), 4))
print("ROC-AUC:", round(roc_auc_score(y_test, rf_prob), 4))
print("PR-AUC:", round(average_precision_score(y_test, rf_prob), 4))





# Save model comparison results

import json

model_results = [
    {
        "Model": "Logistic Regression",
        "Accuracy": accuracy_score(y_test, y_pred),
        "Precision": precision_score(y_test, y_pred),
        "Recall": recall_score(y_test, y_pred),
        "F1 Score": f1_score(y_test, y_pred),
        "ROC-AUC": roc_auc_score(y_test, y_prob),
        "PR-AUC": average_precision_score(y_test, y_prob)
    },
    {
        "Model": "Decision Tree",
        "Accuracy": accuracy_score(y_test, dt_pred),
        "Precision": precision_score(y_test, dt_pred),
        "Recall": recall_score(y_test, dt_pred),
        "F1 Score": f1_score(y_test, dt_pred),
        "ROC-AUC": roc_auc_score(y_test, dt_prob),
        "PR-AUC": average_precision_score(y_test, dt_prob)
    },
    {
        "Model": "Random Forest",
        "Accuracy": accuracy_score(y_test, rf_pred),
        "Precision": precision_score(y_test, rf_pred),
        "Recall": recall_score(y_test, rf_pred),
        "F1 Score": f1_score(y_test, rf_pred),
        "ROC-AUC": roc_auc_score(y_test, rf_prob),
        "PR-AUC": average_precision_score(y_test, rf_prob)
    }
]

comparison_df = pd.DataFrame(model_results)

reports_dir = project_root / "outputs" / "reports"
reports_dir.mkdir(parents=True, exist_ok=True)

comparison_df.to_csv(
    reports_dir / "model_comparison.csv",
    index=False
)

print("\nModel comparison saved successfully.")
print(comparison_df.round(4))



from sklearn.model_selection import StratifiedKFold, cross_validate

# Cross-validation on Random Forest

print("\nStarting 3-fold cross-validation...")

sample_size = 30000

X_cv = X_train.sample(
    n=sample_size,
    random_state=42
)

y_cv = y_train.loc[X_cv.index]

cv = StratifiedKFold(
    n_splits=3,
    shuffle=True,
    random_state=42
)

cv_results = cross_validate(
    random_forest_pipeline,
    X_cv,
    y_cv,
    cv=cv,
    scoring={
        "accuracy": "accuracy",
        "precision": "precision",
        "recall": "recall",
        "f1": "f1",
        "roc_auc": "roc_auc"
    },
    n_jobs=1
)

print("\nCross-validation Results")

for metric in ["accuracy", "precision", "recall", "f1", "roc_auc"]:
    scores = cv_results[f"test_{metric}"]
    print(
        f"{metric}: {scores.mean():.4f} "
        f"+/- {scores.std():.4f}"
    )


    # Save cross-validation results

cv_summary = {}

for metric in ["accuracy", "precision", "recall", "f1", "roc_auc"]:
    scores = cv_results[f"test_{metric}"]

    cv_summary[metric] = {
        "mean": round(scores.mean(), 4),
        "std": round(scores.std(), 4)
    }

cv_report = pd.DataFrame(cv_summary).T

cv_report.to_csv(
    reports_dir / "cross_validation_results.csv",
    index_label="Metric"
)

print("\nCross-validation report saved successfully.")




import joblib

# Save the best model

models_dir = project_root / "models"
models_dir.mkdir(parents=True, exist_ok=True)

joblib.dump(
    random_forest_pipeline,
    models_dir / "best_model.joblib"
)

print("\nBest model saved successfully.")


# Error Analysis

print("\nStarting Error Analysis...")

error_analysis = X_test.copy()

error_analysis["Actual"] = y_test
error_analysis["Predicted"] = rf_pred

error_analysis["Prediction_Result"] = np.select(
    [
        (error_analysis["Actual"] == 1) & (error_analysis["Predicted"] == 1),
        (error_analysis["Actual"] == 0) & (error_analysis["Predicted"] == 0),
        (error_analysis["Actual"] == 0) & (error_analysis["Predicted"] == 1),
        (error_analysis["Actual"] == 1) & (error_analysis["Predicted"] == 0)
    ],
    [
        "True Positive",
        "True Negative",
        "False Positive",
        "False Negative"
    ],
    default="Unknown"
)


error_report = error_analysis[
    "Prediction_Result"
].value_counts().reset_index()

error_report.columns = ["Prediction_Result", "Count"]

error_report.to_csv(
    reports_dir / "error_analysis.csv",
    index=False
)

print("\nError Analysis Results:")
print(error_report)

print("\nError analysis report saved successfully.")


# Save Test Predictions

test_predictions = X_test.copy()

test_predictions["Actual"] = y_test
test_predictions["Predicted"] = rf_pred
test_predictions["Predicted_Probability"] = rf_prob

test_predictions.to_csv(
    reports_dir / "test_predictions.csv",
    index=False
)

print("\nTest predictions saved successfully.")


# Verify Saved Model

loaded_model = joblib.load(models_dir / "best_model.joblib")

sample_data = X_test.head(10)

sample_predictions = loaded_model.predict(sample_data)

print("\nSaved Model Verification:")
print("Sample predictions:", sample_predictions)
print("Number of predictions:", len(sample_predictions))