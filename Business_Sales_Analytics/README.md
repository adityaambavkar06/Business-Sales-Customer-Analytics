# 📊 Business Sales & Customer Analytics System

An end-to-end data analytics project that analyzes business sales, customer behaviour, product performance, profitability, and regional trends using **Python, MySQL, Microsoft Excel, and Power BI**.

## 📌 1. Project Overview

The Business Sales & Customer Analytics System is a data analytics project developed to convert raw business sales data into meaningful insights.

The project focuses on understanding business performance through data cleaning, exploratory data analysis, SQL queries, statistical analysis, and interactive dashboards.

It helps explore important business questions such as:

- Which products generate the highest sales and profit?
- Which regions perform better in terms of sales?
- Which customer segments contribute the most revenue?
- How do customers behave across different segments?
- Which sales channels and payment methods are commonly used?
- How do sales and profits change over time?
- How do discounts relate to profitability?

The project uses multiple analytics tools to demonstrate a complete data analysis workflow.

**Dataset note:** The project uses a simulated sales dataset for educational and portfolio purposes. The findings should not be interpreted as actual company performance.

## 🎯 2. Project Objectives

1. Understand and clean raw business sales data.
2. Perform exploratory data analysis using Python.
3. Analyze sales and customer performance.
4. Perform business analysis using MySQL.
5. Calculate important business KPIs.
6. Identify profitable products and categories.
7. Understand customer segmentation and purchasing behaviour.
8. Create professional Excel reports and dashboards.
9. Develop interactive Power BI dashboards.
10. Generate meaningful business insights to support decision-making.

## 🛠️ 3. Technologies and Tools Used

| Technology | Purpose |
|---|---|
| Python | Data analysis and preprocessing |
| Pandas | Data manipulation and cleaning |
| NumPy | Numerical calculations |
| Matplotlib | Data visualization |
| Seaborn | Statistical visualization |
| MySQL | Database management and SQL analysis |
| Microsoft Excel | Reporting and dashboard creation |
| Power BI | Interactive business intelligence dashboards |
| GitHub | Project version control and portfolio hosting |

## 📁 4. Project Folder Structure

```text
Business_Sales_Analytics/
│
├── dataset/
│   └── business_sales_customer_analytics_dataset.csv
│
├── notebooks/
│   ├── 01_data_understanding.py
│   ├── 02_data_cleaning.py
│   ├── 03_exploratory_data_analysis.py
│   ├── 04_sales_analysis.py
│   ├── 05_customer_analysis.py
│   ├── 06_statistical_analysis.py
│   └── 07_data_visualizations.py
│
├── output/
│   └── Generated analysis and cleaned data files
│
├── charts/
│   └── Generated visualization images
│
├── sql/
│   ├── 01_create_database.sql
│   ├── 02_sales_analysis.sql
│   └── 03_customer_analysis.sql
│
├── excel/
│   └── Business_Sales_Analytics_Report.xlsx
│
├── powerbi/
│   └── Business_Sales_Analytics_Dashboard.pbix
│
├── README.md
└── .gitignore
```

## 📂 5. Dataset Description

The project uses a simulated business sales and customer analytics dataset.

**Dataset size:**
- Total records: 600
- Total columns: 25
- Unique customers: 148
- Unique orders: 600

### Important Dataset Columns

| Column | Description |
|---|---|
| Order_ID | Unique order identifier |
| Order_Date | Date when order was placed |
| Ship_Date | Order shipping date |
| Customer_ID | Unique customer identifier |
| Customer_Name | Customer name |
| Gender | Customer gender |
| Age | Customer age |
| Customer_Segment | Customer business segment |
| City | Customer city |
| State | Customer state |
| Region | Business region |
| Product_ID | Product identifier |
| Product_Name | Product name |
| Category | Product category |
| Sub_Category | Product subcategory |
| Quantity | Quantity purchased |
| Unit_Price | Price per unit |
| Unit_Cost | Cost per unit |
| Discount | Discount percentage |
| Sales | Total sales amount |
| Cost | Total product cost |
| Profit | Profit or loss amount |
| Payment_Mode | Payment method |
| Order_Status | Order delivery status |
| Sales_Channel | Sales channel |

## 🐍 6. Python Data Analysis

Python was used for data understanding, cleaning, analysis, statistical calculations, and visualization.

### 6.1 Data Understanding

- Loaded the original CSV dataset.
- Checked dataset dimensions.
- Examined column names and data types.
- Reviewed the first and last records.
- Generated descriptive statistics.
- Identified data quality issues.

### 6.2 Data Cleaning

- Handled missing values.
- Checked and removed duplicate records where applicable.
- Standardized column values.
- Corrected data types.
- Cleaned inconsistent text values.
- Validated sales, cost, and profit calculations.
- Retained valid negative-profit transactions.

### 6.3 Exploratory Data Analysis (EDA)

Performed exploratory analysis to understand:
- Overall sales performance.
- Product category distribution.
- Regional sales performance.
- Customer segmentation.
- Order trends.
- Profitability patterns.

### 6.4 Sales Analysis

Analyzed:
- Total sales and profit.
- Monthly sales performance.
- Category-wise sales.
- Region-wise sales.
- Product performance.
- Sales channel performance.

### 6.5 Customer Analysis

Analyzed:
- Customer distribution.
- Customer segments.
- Repeat and one-time customers.
- Customer purchasing behaviour.
- Customer sales contribution.

### 6.6 Statistical Analysis

Performed:
- Mean and median calculations.
- Standard deviation.
- Minimum and maximum analysis.
- Correlation analysis.
- Distribution analysis.
- Discount and profit relationship analysis.

### 6.7 Data Visualization

Created eight visualizations using Matplotlib and Seaborn:

1. Monthly Sales Trend
2. Sales by Category
3. Sales by Region
4. Top 10 Products by Sales
5. Profit by Category
6. Sales Channel Distribution
7. Customer Segment Sales
8. Discount vs Profit

## 🗄️ 7. MySQL Analysis

MySQL was used to store the sales dataset and perform business-related SQL analysis.

### Database Details

- Database Name: `business_sales_analytics`
- Main Table: `sales`
- Records Imported: 600

### SQL Concepts Used

- CREATE DATABASE
- CREATE TABLE
- SELECT
- WHERE
- ORDER BY
- GROUP BY
- HAVING
- Aggregate Functions
- COUNT, SUM, AVG, MIN, MAX
- DISTINCT
- INNER JOIN
- LEFT JOIN
- Subqueries
- Data filtering and aggregation
- Date-based analysis

### SQL Files

**01_create_database.sql**
- Database creation
- Table setup
- Dataset preparation and import-related SQL

**02_sales_analysis.sql**
- Sales performance analysis
- Product analysis
- Category analysis
- Regional analysis
- Profit analysis

**03_customer_analysis.sql**
- Customer analysis
- Customer segmentation
- Repeat customer analysis
- Customer purchasing behaviour

## 📗 8. Microsoft Excel Dashboard

An Excel reporting workbook was created to present business performance through tables, charts, and KPI summaries.

**File:** `Business_Sales_Analytics_Report.xlsx`

### Excel Workbook Sheets

| Sheet | Purpose |
|---|---|
| Executive Summary | Important business KPIs |
| Sales Analysis | Sales and profit analysis |
| Customer Analysis | Customer behaviour and segments |
| Product Analysis | Product and category performance |
| Regional Analysis | Region-wise business performance |
| Dashboard | Visual business performance summary |

### Excel Features

- KPI calculations
- Data tables
- Charts and graphs
- Sales performance comparison
- Customer analysis
- Product performance analysis
- Regional insights
- Dashboard reporting

## 📊 9. Power BI Dashboard

An interactive Power BI dashboard was developed to present business insights in a visual and easy-to-understand format.

**File:** `Business_Sales_Analytics_Dashboard.pbix`

### Dashboard Pages

**Page 1: Executive Dashboard**
- Total Sales
- Total Profit
- Total Orders
- Total Customers
- Monthly Sales Trend
- Sales Performance by Category
- Regional Sales Performance
- Top 10 Products by Sales

**Page 2: Product Analysis**
- Top 10 Products by Sales
- Top 10 Products by Profit
- Sales by Product Category
- Profit by Product Category
- Product Quantity Comparison

**Page 3: Customer Analysis**
- Sales by Customer Segment
- Top 10 Customers by Sales
- Repeat vs One-Time Customers
- Customer Distribution by Gender
- Sales by City

**Page 4: Sales Analysis**
- Sales by Sales Channel
- Sales by Payment Mode
- Order Status Distribution
- Average Profit by Discount
- Monthly Profit Trend
- Orders by Region

### Power BI Features

- Interactive KPI cards
- Bar charts
- Column charts
- Line charts
- Donut charts
- Date-based analysis
- Interactive slicers
- Region filtering
- Category filtering
- Customer segment filtering

## 📈 10. Key Business Metrics

The following metrics were calculated from the complete simulated dataset.

| Metric | Value |
|---|---:|
| Total Sales | ₹21,269,310.44 |
| Total Cost | ₹17,269,470.00 |
| Total Profit | ₹3,999,840.44 |
| Total Orders | 600 |
| Unique Customers | 148 |
| Average Order Value | ₹35,448.85 |
| Total Quantity Sold | 1,829 |
| Overall Profit Margin | 18.81% |
| Repeat Customers | 139 |
| One-Time Customers | 9 |

**Important:** These totals include all order statuses, including delivered, returned, and cancelled orders. They are calculated dataset metrics, not verified realized revenue or actual business profit.

## 💡 11. Key Business Insights

The analysis identified several interesting patterns:

1. **Product Performance:** Laptops were the top-selling product in the dataset.

2. **Regional Performance:** The South region generated the highest sales, while the West region had the highest regional profit margin.

3. **Category Performance:** Electronics contributed the largest sales amount, while Stationery recorded the highest category profit margin.

4. **Customer Behaviour:** 139 out of 148 customers were repeat customers.

5. **Customer Segmentation:** Consumer customers contributed the highest overall sales.

6. **Sales Channels:** Online sales represented the largest sales channel contribution.

7. **Payment Methods:** UPI recorded the highest sales amount among the payment methods.

8. **Profitability:** Some orders had negative profit, highlighting the importance of monitoring discounts and costs.

## 📚 12. Learning Outcomes

Through this project, I gained practical experience in:

- Data cleaning and preprocessing.
- Python-based data analysis.
- Exploratory Data Analysis.
- SQL database management.
- Writing business-related SQL queries.
- Statistical analysis.
- Data visualization.
- Microsoft Excel reporting.
- Power BI dashboard development.
- Customer segmentation.
- Business KPI analysis.
- Converting data into meaningful business insights.

## ⚙️ 13. How to Run the Project

### Step 1: Clone the Repository

```bash
git clone https://github.com/YOUR-USERNAME/Business-Sales-Customer-Analytics.git
```

Replace `YOUR-USERNAME` with your GitHub username.

### Step 2: Open the Project Folder

```bash
cd Business-Sales-Customer-Analytics
```

### Step 3: Install Python Dependencies

Create and activate a virtual environment if required.

```bash
python -m venv .venv
```

Windows activation:

```bash
.venv\Scripts\activate
```

Install the Python libraries:

```bash
pip install pandas numpy matplotlib seaborn
```

### Step 4: Run Python Scripts

Run the scripts from the project root directory:

```bash
python notebooks/01_data_understanding.py
python notebooks/02_data_cleaning.py
python notebooks/03_exploratory_data_analysis.py
python notebooks/04_sales_analysis.py
python notebooks/05_customer_analysis.py
python notebooks/06_statistical_analysis.py
python notebooks/07_data_visualizations.py
```

### Step 5: Run MySQL Analysis

1. Open MySQL.
2. Create or select the `business_sales_analytics` database.
3. Import the dataset into the `sales` table.
4. Execute the SQL files in the `sql` folder.

### Step 6: Open Excel Report

Open:

`excel/Business_Sales_Analytics_Report.xlsx`

### Step 7: Open Power BI Dashboard

Open:

`powerbi/Business_Sales_Analytics_Dashboard.pbix`

The CSV dataset may need to be reconnected or its source path updated on another computer.

## 🚀 14. Future Improvements

Possible future enhancements include:

- Sales forecasting using machine learning.
- Customer lifetime value analysis.
- RFM-based customer segmentation.
- Automated data refresh.
- More advanced Power BI DAX measures.
- Interactive business reporting.
- Predictive customer behaviour analysis.

## 👨‍💻 15. Author

**B.Tech Computer Science and Engineering (AI & Data Science)**

Interested in Data Analytics, Business Analytics, Python, SQL, and Business Intelligence.

## 📄 16. License

This project is created for educational and portfolio purposes. The simulated dataset and project materials are provided for demonstration and learning.