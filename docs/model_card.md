# Model Card: Vehicle Collision Injury Prediction

## 1. Model Overview
This project uses machine learning to predict whether a reported vehicle collision involved injuries.

The selected model is Random Forest Classifier.

## 2. Dataset
- Dataset: NYPD Vehicle Collisions
- Total records: 477,732
- Target: INJURY_OCCURRED
- Training records: 382,185
- Testing records: 95,547

## 3. Target Definition
- 1: At least one person was injured.
- 0: No person was reported injured.

## 4. Input Features
- Year
- Month
- Day of week
- Hour
- Borough
- ZIP code
- Latitude
- Longitude
- Vehicle 1 type
- Vehicle 2 type

## 5. Model Performance

| Metric | Result |
|---|---:|
| Accuracy | 0.5892 |
| Precision | 0.2566 |
| Recall | 0.6635 |
| F1 Score | 0.3701 |
| ROC-AUC | 0.6811 |
| PR-AUC | 0.3792 |

## 6. Limitations
- The dataset contains imbalanced target classes.
- Model precision is relatively low.
- Many non-injury collisions are incorrectly classified as injury collisions.
- The model predicts recorded injury outcomes for reported collisions, not future accidents.
- The input features do not establish causation.
- Results depend on the quality and representativeness of the dataset.

## 7. Intended Use
This model is intended for educational and research purposes, including machine learning experimentation and analysis of vehicle collision data.

It is not intended for emergency response, individual risk assessment, or real-world safety decisions.