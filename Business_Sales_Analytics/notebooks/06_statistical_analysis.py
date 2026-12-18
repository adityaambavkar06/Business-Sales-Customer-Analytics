
import pandas as pd
import numpy as np
import os

# Step 1: Load Cleaned Dataset
file_path = r"D:\Business_Sales_Analytics\output\cleaned_sales_data.csv"

df = pd.read_csv(file_path)

print("STATISTICAL ANALYSIS")
print("Dataset Loaded:", df.shape)

# Step 2: Descriptive Statistics
print("\nDESCRIPTIVE STATISTICS")

columns = ["Sales", "Cost", "Profit", "Quantity", "Discount", "Age"]

print(df[columns].describe().round(2))

# Step 3: Mean, Median and Mode
print("\nMEAN, MEDIAN AND MODE")

for column in columns:
    print(f"\n{column}")
    print("Mean:", round(df[column].mean(), 2))
    print("Median:", round(df[column].median(), 2))
    print("Mode:", df[column].mode().iloc[0])

# Step 4: Variance and Standard Deviation
print("\nVARIANCE AND STANDARD DEVIATION")

for column in columns:
    print(f"\n{column}")
    print("Variance:", round(df[column].var(), 2))
    print("Standard Deviation:", round(df[column].std(), 2))

# Step 5: Correlation Analysis
print("\nCORRELATION ANALYSIS")

correlation = df[
    ["Sales", "Cost", "Profit", "Quantity", "Discount", "Age"]
].corr()

print(correlation.round(3))

# Step 6: Discount and Profit Relationship
print("\nDISCOUNT AND PROFIT RELATIONSHIP")

discount_profit = df.groupby("Discount").agg(
    Average_Sales=("Sales", "mean"),
    Average_Profit=("Profit", "mean"),
    Total_Orders=("Order_ID", "nunique")
)

print(discount_profit.round(2))

# Step 7: Outlier Detection using IQR
print("\nOUTLIER DETECTION")

for column in ["Sales", "Cost", "Profit"]:
    Q1 = df[column].quantile(0.25)
    Q3 = df[column].quantile(0.75)

    IQR = Q3 - Q1

    lower_limit = Q1 - 1.5 * IQR
    upper_limit = Q3 + 1.5 * IQR

    outliers = df[
        (df[column] < lower_limit) |
        (df[column] > upper_limit)
    ]

    print(f"\n{column}")
    print("Lower Limit:", round(lower_limit, 2))
    print("Upper Limit:", round(upper_limit, 2))
    print("Number of Outliers:", len(outliers))

# Step 8: Save Statistical Results
output_folder = r"D:\Business_Sales_Analytics\output\analysis_results"

os.makedirs(output_folder, exist_ok=True)

correlation.to_csv(
    os.path.join(output_folder, "correlation_analysis.csv")
)

discount_profit.to_csv(
    os.path.join(output_folder, "discount_profit_analysis.csv")
)

print("\nSTATISTICAL ANALYSIS RESULTS SAVED SUCCESSFULLY")
