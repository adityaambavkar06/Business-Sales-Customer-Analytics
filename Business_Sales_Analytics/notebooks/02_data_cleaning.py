
import pandas as pd
import numpy as np
import os

# Step 1: Load Dataset
file_path = r"D:\Business_Sales_Analytics\dataset\business_sales_customer_analytics_dataset.csv"

df = pd.read_csv(file_path)

# Step 2: Convert Date Columns
df["Order_Date"] = pd.to_datetime(df["Order_Date"], errors="coerce")
df["Ship_Date"] = pd.to_datetime(df["Ship_Date"], errors="coerce")

# Step 3: Remove Duplicate Records
df = df.drop_duplicates()

# Step 4: Standardize Text Columns
text_columns = df.select_dtypes(include=["object", "str"]).columns

for column in text_columns:
    df[column] = df[column].str.strip()

# Step 5: Create Output Folder
output_folder = r"D:\Business_Sales_Analytics\output"

os.makedirs(output_folder, exist_ok=True)

# Step 6: Export Cleaned Dataset
output_path = os.path.join(output_folder, "cleaned_sales_data.csv")

df.to_csv(output_path, index=False)

# Step 7: Display Results
print("DATA CLEANING COMPLETED")

print("\nCleaned Dataset Shape:")
print(df.shape)

print("\nRemaining Missing Values:")
print(df.isnull().sum().sum())

print("\nRemaining Duplicate Records:")
print(df.duplicated().sum())

print("\nNegative Profit Records:")
print((df["Profit"] < 0).sum())

print("\nCleaned Dataset Saved Successfully:")
print(output_path)
