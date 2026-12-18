
import pandas as pd
import numpy as np
import os

# Step 1: Load Cleaned Dataset
file_path = r"D:\Business_Sales_Analytics\output\cleaned_sales_data.csv"

df = pd.read_csv(file_path)

# Convert Order Date
df["Order_Date"] = pd.to_datetime(df["Order_Date"])

print("SALES AND PRODUCT ANALYSIS")
print("Dataset Loaded:", df.shape)

# Step 2: Yearly Sales Analysis
df["Year"] = df["Order_Date"].dt.year

print("\nYEARLY SALES")
yearly_sales = df.groupby("Year")["Sales"].sum()
print(yearly_sales)

# Step 3: Yearly Profit Analysis
print("\nYEARLY PROFIT")
yearly_profit = df.groupby("Year")["Profit"].sum()
print(yearly_profit)

# Step 4: Monthly Sales Analysis
df["Month"] = df["Order_Date"].dt.to_period("M")

print("\nMONTHLY SALES")
monthly_sales = df.groupby("Month")["Sales"].sum()
print(monthly_sales)

# Step 5: Top 10 Products by Sales
print("\nTOP 10 PRODUCTS BY SALES")

top_products_sales = (
    df.groupby("Product_Name")["Sales"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

print(top_products_sales)

# Step 6: Top 10 Products by Profit
print("\nTOP 10 PRODUCTS BY PROFIT")

top_products_profit = (
    df.groupby("Product_Name")["Profit"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

print(top_products_profit)

# Step 7: Category Performance
print("\nCATEGORY PERFORMANCE")

category_performance = df.groupby("Category").agg(
    Total_Sales=("Sales", "sum"),
    Total_Cost=("Cost", "sum"),
    Total_Profit=("Profit", "sum"),
    Total_Quantity=("Quantity", "sum"),
    Total_Orders=("Order_ID", "nunique")
)

category_performance["Profit_Margin"] = (
    category_performance["Total_Profit"] /
    category_performance["Total_Sales"] * 100
)

print(category_performance.sort_values(
    by="Total_Sales", ascending=False
).round(2))

# Step 8: Regional Performance
print("\nREGIONAL PERFORMANCE")

regional_performance = df.groupby("Region").agg(
    Total_Sales=("Sales", "sum"),
    Total_Profit=("Profit", "sum"),
    Total_Orders=("Order_ID", "nunique")
)

print(regional_performance.sort_values(
    by="Total_Sales", ascending=False
).round(2))

# Step 9: Sales Channel Performance
print("\nSALES CHANNEL PERFORMANCE")

channel_performance = df.groupby("Sales_Channel").agg(
    Total_Sales=("Sales", "sum"),
    Total_Profit=("Profit", "sum"),
    Total_Orders=("Order_ID", "nunique")
)

print(channel_performance.sort_values(
    by="Total_Sales", ascending=False
).round(2))

# Step 10: Discount Analysis
print("\nDISCOUNT ANALYSIS")

discount_analysis = df.groupby("Discount").agg(
    Total_Orders=("Order_ID", "nunique"),
    Total_Sales=("Sales", "sum"),
    Total_Profit=("Profit", "sum")
)

print(discount_analysis.round(2))

# Step 11: Save Analysis Results
output_folder = r"D:\Business_Sales_Analytics\output\analysis_results"

os.makedirs(output_folder, exist_ok=True)

yearly_sales.to_csv(
    os.path.join(output_folder, "yearly_sales.csv")
)

yearly_profit.to_csv(
    os.path.join(output_folder, "yearly_profit.csv")
)

top_products_sales.to_csv(
    os.path.join(output_folder, "top_products_sales.csv")
)

top_products_profit.to_csv(
    os.path.join(output_folder, "top_products_profit.csv")
)

category_performance.to_csv(
    os.path.join(output_folder, "category_performance.csv")
)

regional_performance.to_csv(
    os.path.join(output_folder, "regional_performance.csv")
)

channel_performance.to_csv(
    os.path.join(output_folder, "channel_performance.csv")
)

discount_analysis.to_csv(
    os.path.join(output_folder, "discount_analysis.csv")
)

print("\nALL SALES ANALYSIS RESULTS SAVED SUCCESSFULLY")
