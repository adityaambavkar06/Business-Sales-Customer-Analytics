
-- Business Sales & Customer Analytics Project
-- File 03: Customer Analysis

USE business_sales_analytics;

-- 1. Total Customer Overview
SELECT
    COUNT(DISTINCT Customer_ID) AS Total_Customers,
    ROUND(AVG(Age), 2) AS Average_Customer_Age,
    COUNT(DISTINCT City) AS Total_Cities
FROM sales;

-- 2. Customer Segment Analysis
SELECT
    Customer_Segment,
    COUNT(DISTINCT Customer_ID) AS Total_Customers,
    COUNT(*) AS Total_Orders,
    ROUND(SUM(Sales), 2) AS Total_Sales,
    ROUND(SUM(Profit), 2) AS Total_Profit,
    ROUND((SUM(Profit) / SUM(Sales)) * 100, 2) AS Profit_Margin
FROM sales
GROUP BY Customer_Segment
ORDER BY Total_Sales DESC;

-- 3. Top 10 Customers by Sales
SELECT
    Customer_ID,
    Customer_Name,
    COUNT(*) AS Total_Orders,
    ROUND(SUM(Sales), 2) AS Total_Sales,
    ROUND(SUM(Profit), 2) AS Total_Profit
FROM sales
GROUP BY Customer_ID, Customer_Name
ORDER BY Total_Sales DESC
LIMIT 10;

-- 4. City-wise Customer Analysis
SELECT
    City,
    COUNT(DISTINCT Customer_ID) AS Total_Customers,
    COUNT(*) AS Total_Orders,
    ROUND(SUM(Sales), 2) AS Total_Sales,
    ROUND(SUM(Profit), 2) AS Total_Profit
FROM sales
GROUP BY City
ORDER BY Total_Sales DESC;

-- 5. State-wise Customer Analysis
SELECT
    State,
    COUNT(DISTINCT Customer_ID) AS Total_Customers,
    ROUND(SUM(Sales), 2) AS Total_Sales,
    ROUND(SUM(Profit), 2) AS Total_Profit
FROM sales
GROUP BY State
ORDER BY Total_Sales DESC;

-- 6. Repeat vs One-time Customers
SELECT
    CASE
        WHEN Customer_Order_Count > 1 THEN 'Repeat Customer'
        ELSE 'One-time Customer'
    END AS Customer_Type,
    COUNT(*) AS Total_Customers
FROM (
    SELECT
        Customer_ID,
        COUNT(*) AS Customer_Order_Count
    FROM sales
    GROUP BY Customer_ID
) AS customer_orders
GROUP BY Customer_Type;

-- 7. Average Orders per Customer
SELECT
    ROUND(COUNT(*) / COUNT(DISTINCT Customer_ID), 2)
    AS Average_Orders_Per_Customer
FROM sales;

-- 8. Gender-wise Customer Analysis
SELECT
    Gender,
    COUNT(DISTINCT Customer_ID) AS Total_Customers,
    COUNT(*) AS Total_Orders,
    ROUND(SUM(Sales), 2) AS Total_Sales,
    ROUND(SUM(Profit), 2) AS Total_Profit
FROM sales
GROUP BY Gender
ORDER BY Total_Sales DESC;

-- 9. Customer Payment Mode Analysis
SELECT
    Payment_Mode,
    COUNT(*) AS Total_Orders,
    ROUND(SUM(Sales), 2) AS Total_Sales
FROM sales
GROUP BY Payment_Mode
ORDER BY Total_Sales DESC;

-- 10. Customer Order Frequency
SELECT
    Customer_ID,
    Customer_Name,
    COUNT(*) AS Total_Orders,
    ROUND(SUM(Sales), 2) AS Total_Sales
FROM sales
GROUP BY Customer_ID, Customer_Name
ORDER BY Total_Orders DESC
LIMIT 10;
