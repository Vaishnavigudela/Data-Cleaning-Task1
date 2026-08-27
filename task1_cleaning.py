# ============================================================
# Task 1: Data Cleaning and Preprocessing
# Dataset: Mall Customer Segmentation Data
# Tool: Python - Pandas
# ============================================================

import pandas as pd

# ------------------------------------------------------------
# 1. Load the raw dataset
# ------------------------------------------------------------

df = pd.read_csv("Mall_Customers.csv")

print("=" * 60)
print("DATA CLEANING AND PREPROCESSING")
print("=" * 60)

# ------------------------------------------------------------
# 2. Initial dataset information
# ------------------------------------------------------------

print("\n1. INITIAL DATASET INFORMATION")
print("-" * 40)

print("Dataset shape:", df.shape)

print("\nOriginal column names:")
print(df.columns.tolist())

print("\nOriginal data types:")
print(df.dtypes)

# ------------------------------------------------------------
# 3. Check for missing values
# ------------------------------------------------------------

print("\n2. MISSING VALUE CHECK")
print("-" * 40)

missing_values = df.isnull().sum()
print(missing_values)

if missing_values.sum() == 0:
    print("Result: No missing values found.")
else:
    print("Result: Missing values found.")

# ------------------------------------------------------------
# 4. Check for duplicate records
# ------------------------------------------------------------

print("\n3. DUPLICATE CHECK")
print("-" * 40)

duplicate_count = df.duplicated().sum()
print("Number of duplicate rows:", duplicate_count)

if duplicate_count > 0:
    df = df.drop_duplicates()
    print("Duplicate rows removed.")
else:
    print("Result: No duplicate rows found.")

# ------------------------------------------------------------
# 5. Check text consistency
# ------------------------------------------------------------

print("\n4. TEXT VALUE CHECK")
print("-" * 40)

print("Unique Gender values:")
print(df["Gender"].unique())

# Standardize Gender values
df["Gender"] = df["Gender"].str.strip().str.title()

print("\nGender values after standardization:")
print(df["Gender"].unique())

# ------------------------------------------------------------
# 6. Clean column names
# ------------------------------------------------------------

print("\n5. COLUMN NAME STANDARDIZATION")
print("-" * 40)

df.columns = [
    "customer_id",
    "gender",
    "age",
    "annual_income",
    "spending_score"
]

print("Cleaned column names:")
print(df.columns.tolist())

# ------------------------------------------------------------
# 7. Check numerical values
# ------------------------------------------------------------

print("\n6. NUMERICAL VALUE CHECK")
print("-" * 40)

print("Minimum values:")
print(df[["age", "annual_income", "spending_score"]].min())

print("\nMaximum values:")
print(df[["age", "annual_income", "spending_score"]].max())

# ------------------------------------------------------------
# 8. Check and fix data types
# ------------------------------------------------------------

print("\n7. DATA TYPE CHECK")
print("-" * 40)

df["customer_id"] = df["customer_id"].astype(int)
df["age"] = df["age"].astype(int)
df["annual_income"] = df["annual_income"].astype(int)
df["spending_score"] = df["spending_score"].astype(int)
df["gender"] = df["gender"].astype(str)

print("Final data types:")
print(df.dtypes)

# ------------------------------------------------------------
# 9. Final data quality check
# ------------------------------------------------------------

print("\n8. FINAL DATA QUALITY CHECK")
print("-" * 40)

print("Missing values after cleaning:")
print(df.isnull().sum())

print("\nDuplicate rows after cleaning:")
print(df.duplicated().sum())

print("\nFinal dataset shape:", df.shape)

# ------------------------------------------------------------
# 10. Save the cleaned dataset
# ------------------------------------------------------------

output_file = "Mall_Customers_Cleaned.csv"

df.to_csv(output_file, index=False)

print("\n9. OUTPUT")
print("-" * 40)
print(f"Cleaned dataset saved as: {output_file}")

print("\nFirst 5 rows of cleaned dataset:")
print(df.head())

print("\n" + "=" * 60)
print("DATA CLEANING COMPLETED SUCCESSFULLY")
print("=" * 60)