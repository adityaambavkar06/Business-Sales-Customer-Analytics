
import pandas as pd
import numpy as np

# Step 1: Load Cleaned Dataset
file_path = r"D:\Business_Sales_Analytics\output\cleaned_sales_data.csv"

df = pd.read_csv(file_path)

# Step 2: Dataset Overview
print("DATASET OVERVIEW")
print("Shape:", df.shape)

# Step 3: Overall Business Metrics
print("\nOVERALL BUSINESS METRICS")

print("Total Orders:", df["Order_ID"].nunique())
print("Total Customers:", df["Customer_ID"].nunique())
print("Total Sales:", round(df["Sales"].sum(), 2))
print("Total Cost:", round(df["Cost"].sum(), 2))
print("Total Profit:", round(df["Profit"].sum(), 2))
print("Average Order Value:", round(df["Sales"].mean(), 2))
print("Total Quantity Sold:", df["Quantity"].sum())

# Step 4: Order Status Analysis
print("\nORDER STATUS ANALYSIS")
print(df["Order_Status"].value_counts())

# Step 5: Sales by Region
print("\nSALES BY REGION")
print(
    df.groupby("Region")["Sales"]
    .sum()
    .sort_values(ascending=False)
)

# Step 6: Profit by Region
print("\nPROFIT BY REGION")
print(
    df.groupby("Region")["Profit"]
    .sum()
    .sort_values(ascending=False)
)

# Step 7: Sales by Category
print("\nSALES BY CATEGORY")
print(
    df.groupby("Category")["Sales"]
    .sum()
    .sort_values(ascending=False)
)

# Step 8: Profit by Category
print("\nPROFIT BY CATEGORY")
print(
    df.groupby("Category")["Profit"]
    .sum()
    .sort_values(ascending=False)
)

# Step 9: Sales by Channel
print("\nSALES BY CHANNEL")
print(
    df.groupby("Sales_Channel")["Sales"]
    .sum()
    .sort_values(ascending=False)
)

# Step 10: Monthly Sales
df["Order_Date"] = pd.to_datetime(df["Order_Date"])

df["Month"] = df["Order_Date"].dt.to_period("M")

print("\nMONTHLY SALES")
print(
    df.groupby("Month")["Sales"]
    .sum()
    .sort_index()
)

print("\nEXPLORATORY DATA ANALYSIS COMPLETED")
