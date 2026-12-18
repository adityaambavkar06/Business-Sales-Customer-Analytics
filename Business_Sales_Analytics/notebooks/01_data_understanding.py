
import pandas as pd
import numpy as np
import os

# Step 1: Load Dataset
file_path = r"D:\Business_Sales_Analytics\dataset\business_sales_customer_analytics_dataset.csv"

df = pd.read_csv(file_path)

print("\nDATASET LOADED SUCCESSFULLY")

# Step 2: Dataset Dimensions
print("\nDataset Shape:")
print(df.shape)

# Step 3: First 5 Records
print("\nFirst 5 Records:")
print(df.head())

# Step 4: Last 5 Records
print("\nLast 5 Records:")
print(df.tail())

# Step 5: Column Names
print("\nColumn Names:")
print(df.columns.tolist())

# Step 6: Dataset Information
print("\nDataset Information:")
df.info()

# Step 7: Statistical Summary
print("\nStatistical Summary:")
print(df.describe(include="all"))

# Step 8: Missing Values
print("\nMissing Values:")
print(df.isnull().sum())

# Step 9: Duplicate Records
print("\nTotal Duplicate Records:")
print(df.duplicated().sum())

# Step 10: Data Types
print("\nColumn Data Types:")
print(df.dtypes)

print("\nDATA UNDERSTANDING COMPLETED")
