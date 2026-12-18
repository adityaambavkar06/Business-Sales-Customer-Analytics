
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Project paths
BASE_DIR = r"D:\Business_Sales_Analytics"
DATA_PATH = os.path.join(BASE_DIR, "output", "cleaned_sales_data.csv")
CHART_DIR = os.path.join(BASE_DIR, "charts")

# Create charts folder if it does not exist
os.makedirs(CHART_DIR, exist_ok=True)

# Load dataset
df = pd.read_csv(DATA_PATH)
df["Order_Date"] = pd.to_datetime(df["Order_Date"])

sns.set_theme(style="whitegrid")

print("Dataset Loaded:", df.shape)
print("Generating charts...")

# 1. Monthly Sales Trend
monthly_sales = df.groupby(
    df["Order_Date"].dt.to_period("M")
)["Sales"].sum()

plt.figure(figsize=(12, 6))
monthly_sales.index = monthly_sales.index.astype(str)
monthly_sales.plot(marker="o")
plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Sales (₹)")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig(os.path.join(CHART_DIR, "01_monthly_sales_trend.png"))
plt.close()

# 2. Sales by Category
category_sales = df.groupby("Category")["Sales"].sum().sort_values()

plt.figure(figsize=(10, 6))
category_sales.plot(kind="barh")
plt.title("Sales by Category")
plt.xlabel("Sales (₹)")
plt.ylabel("Category")
plt.tight_layout()
plt.savefig(os.path.join(CHART_DIR, "02_sales_by_category.png"))
plt.close()

# 3. Sales by Region
region_sales = df.groupby("Region")["Sales"].sum().sort_values()

plt.figure(figsize=(8, 5))
region_sales.plot(kind="bar", color="steelblue")
plt.title("Sales by Region")
plt.xlabel("Region")
plt.ylabel("Sales (₹)")
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig(os.path.join(CHART_DIR, "03_sales_by_region.png"))
plt.close()

# 4. Top 10 Products by Sales
top_products = df.groupby("Product_Name")["Sales"].sum().nlargest(10).sort_values()

plt.figure(figsize=(10, 6))
top_products.plot(kind="barh", color="teal")
plt.title("Top 10 Products by Sales")
plt.xlabel("Sales (₹)")
plt.tight_layout()
plt.savefig(os.path.join(CHART_DIR, "04_top_10_products.png"))
plt.close()

# 5. Profit by Category
category_profit = df.groupby("Category")["Profit"].sum().sort_values()

plt.figure(figsize=(10, 6))
category_profit.plot(kind="bar", color="seagreen")
plt.title("Profit by Category")
plt.xlabel("Category")
plt.ylabel("Profit (₹)")
plt.xticks(rotation=30)
plt.tight_layout()
plt.savefig(os.path.join(CHART_DIR, "05_profit_by_category.png"))
plt.close()

# 6. Sales Channel Distribution
channel_sales = df.groupby("Sales_Channel")["Sales"].sum()

plt.figure(figsize=(7, 7))
channel_sales.plot(kind="pie", autopct="%1.1f%%", startangle=90)
plt.title("Sales Channel Distribution")
plt.ylabel("")
plt.tight_layout()
plt.savefig(os.path.join(CHART_DIR, "06_sales_channel_distribution.png"))
plt.close()

# 7. Sales by Customer Segment
segment_sales = df.groupby("Customer_Segment")["Sales"].sum().sort_values()

plt.figure(figsize=(9, 5))
segment_sales.plot(kind="bar", color="coral")
plt.title("Sales by Customer Segment")
plt.xlabel("Customer Segment")
plt.ylabel("Sales (₹)")
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig(os.path.join(CHART_DIR, "07_customer_segment_sales.png"))
plt.close()

# 8. Discount vs Average Profit
discount_profit = df.groupby("Discount")["Profit"].mean()

plt.figure(figsize=(8, 5))
discount_profit.plot(kind="line", marker="o", color="purple")
plt.title("Discount vs Average Profit")
plt.xlabel("Discount")
plt.ylabel("Average Profit (₹)")
plt.tight_layout()
plt.savefig(os.path.join(CHART_DIR, "08_discount_vs_profit.png"))
plt.close()

print("\nALL 8 CHARTS GENERATED SUCCESSFULLY!")
print("Charts saved in:", CHART_DIR)
