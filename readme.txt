HR Employee Attrition Prediction Studio
========================================

Overview
--------
A Streamlit web application that predicts employee attrition using a
Logistic Regression model trained on the IBM HR Analytics dataset.

Project Files
-------------
app.py                          - Main Streamlit application
Logistic_regression.ipynb       - Jupyter notebook with model development
attrition_model.joblib          - Saved trained model
WA_Fn-UseC_-HR-Employee-Attrition*.csv  - Dataset

Features
--------
- Prediction Studio  : Input employee details and predict attrition risk
- Model Performance  : Accuracy, confusion matrix, classification report
- Data Insights      : EDA charts (attrition distribution, income, department)
- About the Model    : Pipeline and preprocessing details

ML Pipeline
-----------
1. Class balancing via minority upsampling (sklearn.utils.resample)
2. Binary cleanup: Gender and OverTime mapped to 0/1
3. Numerical features: Median imputation + StandardScaler
4. Categorical features: Most-frequent imputation + OneHotEncoder(drop='first')
5. Model: LogisticRegression (scikit-learn)
6. Train/test split: 80/20, random_state=42

Requirements
------------
pip install streamlit pandas numpy scikit-learn plotly joblib

Run
---
streamlit run app.py

Dataset
-------
IBM HR Analytics Employee Attrition & Performance
Source: https://www.kaggle.com/datasets/pavansubhasht/ibm-hr-analytics-attrition-dataset
