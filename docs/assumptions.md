
# Data Cleaning Assumptions and Limitations

## 1. Missing Values

- Missing borough values are preserved.
- Missing ZIP codes and location coordinates are not filled with invented values.
- Missing vehicle information is retained because some collisions involve fewer vehicles.
- OFF STREET NAME has a high percentage of missing values, so it is not automatically removed.

## 2. Duplicate Records

- Completely duplicated rows are checked.
- Duplicate records are removed using Pandas drop_duplicates().
- UNIQUE KEY values are checked for missing and duplicate values.

## 3. Date and Time

- DATE is converted into datetime format.
- Invalid dates are converted to missing values.
- TIME is retained in its original format because the recorded values are valid.

## 4. Text Standardization

- Extra spaces are removed from text fields.
- Text categories are converted to uppercase.
- This helps maintain consistent category names.

## 5. Numerical Values

- Negative injury and death counts are considered invalid.
- No negative injury or death counts were found.
- Suspicious geographic coordinates should be investigated separately.

## 6. Target Variable

The machine learning target variable is:

INJURY_OCCURRED

- 1 means at least one person was injured.
- 0 means no person was reported injured.

It is derived from PERSONS INJURED.

This source column and related injury outcome columns must not be used as model input features because they would cause target leakage.

## 7. Limitations

- The dataset contains missing location information.
- Some vehicle fields have very high missing-value percentages.
- Contributing factors may be recorded after a collision and may not be available before an accident.
- The dataset covers 2015 through February 2017, not complete years for all periods.
- The dataset represents reported collisions and may not represent every road incident.





## Model Training and Data Leakage

- The target variable is INJURY_OCCURRED.
- PERSONS INJURED was excluded from input features because it directly determines the target.
- PERSONS KILLED and other injury/death outcome counts were excluded.
- Vehicle contributing factors were excluded because they may be recorded after investigation.
- Training and testing data were separated before fitting preprocessing and machine learning pipelines.
- Stratified splitting was used to preserve the target distribution.
- Cross-validation was performed using a 30,000-row sample of the training data.

## Model Evaluation Limitations

- Random Forest achieved an F1 score of 0.3701.
- Precision was 0.2566, indicating many false positive predictions.
- Recall was 0.6635, meaning some injury cases were still missed.
- The model uses collision-level information and does not predict injuries before an accident occurs.
- Model performance may vary across locations and time periods.