# Task 1: Data Cleaning and Preprocessing

## Project Overview

This project was completed as part of a Data Analyst Internship.

The objective was to clean and preprocess the Mall Customer Segmentation dataset using Python and Pandas.

## Dataset

Dataset: Mall Customer Segmentation Data

Original dataset size: 200 rows × 5 columns

Original columns:
- CustomerID
- Gender
- Age
- Annual Income (k$)
- Spending Score (1-100)

## Tools Used

- Python 3.13
- Pandas
- VS Code

## Data Cleaning Performed

### 1. Missing Values

Missing values were checked using Pandas.

Result: No missing values were found.

### 2. Duplicate Records

Duplicate rows were checked using Pandas.

Result: No duplicate rows were found.

### 3. Gender Standardization

The Gender column was checked and standardized.

The dataset contains:
- Male
- Female

### 4. Column Name Cleaning

The column names were changed to a clean and consistent format.

Original:
- CustomerID
- Gender
- Age
- Annual Income (k$)
- Spending Score (1-100)

Cleaned:
- customer_id
- gender
- age
- annual_income
- spending_score

### 5. Numerical Value Validation

The numerical values were checked for invalid values.

- Age: 18–70
- Annual Income: 15–137 k$
- Spending Score: 1–99

No invalid values were found.

### 6. Data Type Check

The data types were checked and found to be appropriate.

## Final Result

- Rows: 200
- Columns: 5
- Missing values: 0
- Duplicate rows: 0
- Column names: Standardized
- Data types: Validated

The cleaned dataset is ready for further analysis.

## Project Files

- Mall_Customers.csv — Original dataset
- Mall_Customers_Cleaned.csv — Cleaned dataset
- task1_cleaning.py — Python cleaning script
- README.md — Project documentation

## Conclusion

This project provided practical experience in data cleaning and preprocessing using Python and Pandas. The dataset was checked for missing values, duplicates, inconsistent text, invalid values, and data type issues before being exported as a clean dataset.