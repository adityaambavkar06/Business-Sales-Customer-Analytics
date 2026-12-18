
import pandas as pd
import numpy as np
import os

# Step 1: Load Cleaned Dataset
file_path = r"D:\Business_Sales_Analytics\output\cleaned_sales_data.csv"

df = pd.read_csv(file_path)

print("CUSTOMER ANALYSIS")
print("Dataset Loaded:", df.shape)

# Step 2: Customer Overview
print("\nCUSTOMER OVERVIEW")

print("Total Customers:", df["Customer_ID"].nunique())
print("Average Customer Age:", round(df["Age"].mean(), 2))
print("Unique Cities:", df["City"].nunique())

# Step 3: Customer Segment Analysis
print("\nCUSTOMER SEGMENT ANALYSIS")

segment_analysis = df.groupby("Customer_Segment").agg(
    Total_Customers=("Customer_ID", "nunique"),
    Total_Orders=("Order_ID", "nunique"),
    Total_Sales=("Sales", "sum"),
    Total_Profit=("Profit", "sum")
)

segment_analysis["Profit_Margin"] = (
    segment_analysis["Total_Profit"] /
    segment_analysis["Total_Sales"] * 100
)

print(segment_analysis.round(2))

# Step 4: Top 10 Customers by Sales
print("\nTOP 10 CUSTOMERS BY SALES")

top_customers = df.groupby("Customer_Name").agg(
    Total_Sales=("Sales", "sum"),
    Total_Orders=("Order_ID", "nunique"),
    Total_Profit=("Profit", "sum")
)

top_customers = top_customers.sort_values(
    by="Total_Sales", ascending=False
).head(10)

print(top_customers.round(2))

# Step 5: City-wise Customer Analysis
print("\nCITY-WISE CUSTOMER ANALYSIS")

city_analysis = df.groupby("City").agg(
    Total_Customers=("Customer_ID", "nunique"),
    Total_Orders=("Order_ID", "nunique"),
    Total_Sales=("Sales", "sum"),
    Total_Profit=("Profit", "sum")
)

print(city_analysis.sort_values(
    by="Total_Sales", ascending=False
).head(10).round(2))

# Step 6: State-wise Customer Analysis
print("\nSTATE-WISE CUSTOMER ANALYSIS")

state_analysis = df.groupby("State").agg(
    Total_Customers=("Customer_ID", "nunique"),
    Total_Sales=("Sales", "sum"),
    Total_Profit=("Profit", "sum")
)

print(state_analysis.sort_values(
    by="Total_Sales", ascending=False
).head(10).round(2))

# Step 7: Repeat Customer Analysis
print("\nREPEAT CUSTOMER ANALYSIS")

customer_orders = df.groupby("Customer_ID").agg(
    Total_Orders=("Order_ID", "nunique"),
    Total_Sales=("Sales", "sum"),
    Total_Profit=("Profit", "sum")
)

repeat_customers = customer_orders[
    customer_orders["Total_Orders"] > 1
]

print("Total Repeat Customers:", len(repeat_customers))
print(
    "Repeat Customer Percentage:",
    round(len(repeat_customers) / len(customer_orders) * 100, 2),
    "%"
)

print("Average Orders per Customer:",
      round(customer_orders["Total_Orders"].mean(), 2))

# Step 8: Customer Gender Analysis
print("\nCUSTOMER GENDER ANALYSIS")

gender_analysis = df.groupby("Gender").agg(
    Total_Customers=("Customer_ID", "nunique"),
    Total_Orders=("Order_ID", "nunique"),
    Total_Sales=("Sales", "sum"),
    Total_Profit=("Profit", "sum")
)

print(gender_analysis.round(2))

# Step 9: Save Results
output_folder = r"D:\Business_Sales_Analytics\output\analysis_results"

os.makedirs(output_folder, exist_ok=True)

segment_analysis.to_csv(
    os.path.join(output_folder, "customer_segment_analysis.csv")
)

top_customers.to_csv(
    os.path.join(output_folder, "top_10_customers.csv")
)

city_analysis.to_csv(
    os.path.join(output_folder, "city_customer_analysis.csv")
)

state_analysis.to_csv(
    os.path.join(output_folder, "state_customer_analysis.csv")
)

customer_orders.to_csv(
    os.path.join(output_folder, "customer_order_analysis.csv")
)

gender_analysis.to_csv(
    os.path.join(output_folder, "customer_gender_analysis.csv")
)

print("\nALL CUSTOMER ANALYSIS RESULTS SAVED SUCCESSFULLY")
