
-- Business Sales & Customer Analytics Project
-- File 02: Sales and Product Analysis

USE business_sales_analytics;

-- 1. Overall Business Performance
SELECT
    COUNT(*) AS Total_Orders,
    COUNT(DISTINCT Customer_ID) AS Total_Customers,
    SUM(Quantity) AS Total_Quantity,
    ROUND(SUM(Sales), 2) AS Total_Sales,
    ROUND(SUM(Cost), 2) AS Total_Cost,
    ROUND(SUM(Profit), 2) AS Total_Profit,
    ROUND(AVG(Sales), 2) AS Average_Order_Value
FROM sales;

-- 2. Yearly Sales Performance
SELECT
    YEAR(Order_Date) AS Year,
    COUNT(*) AS Total_Orders,
    ROUND(SUM(Sales), 2) AS Total_Sales,
    ROUND(SUM(Profit), 2) AS Total_Profit
FROM sales
GROUP BY YEAR(Order_Date)
ORDER BY Year;

-- 3. Monthly Sales Performance
SELECT
    DATE_FORMAT(Order_Date, '%Y-%m') AS Month,
    COUNT(*) AS Total_Orders,
    ROUND(SUM(Sales), 2) AS Total_Sales,
    ROUND(SUM(Profit), 2) AS Total_Profit
FROM sales
GROUP BY DATE_FORMAT(Order_Date, '%Y-%m')
ORDER BY Month;

-- 4. Category Performance
SELECT
    Category,
    COUNT(*) AS Total_Orders,
    SUM(Quantity) AS Total_Quantity,
    ROUND(SUM(Sales), 2) AS Total_Sales,
    ROUND(SUM(Profit), 2) AS Total_Profit
FROM sales
GROUP BY Category
ORDER BY Total_Sales DESC;

-- 5. Regional Sales Performance
SELECT
    Region,
    COUNT(*) AS Total_Orders,
    ROUND(SUM(Sales), 2) AS Total_Sales,
    ROUND(SUM(Profit), 2) AS Total_Profit
FROM sales
GROUP BY Region
ORDER BY Total_Sales DESC;

-- 6. Sales Channel Performance
SELECT
    Sales_Channel,
    COUNT(*) AS Total_Orders,
    ROUND(SUM(Sales), 2) AS Total_Sales,
    ROUND(SUM(Profit), 2) AS Total_Profit
FROM sales
GROUP BY Sales_Channel
ORDER BY Total_Sales DESC;

-- 7. Top 10 Products by Sales
SELECT
    Product_Name,
    SUM(Quantity) AS Total_Quantity,
    ROUND(SUM(Sales), 2) AS Total_Sales,
    ROUND(SUM(Profit), 2) AS Total_Profit
FROM sales
GROUP BY Product_Name
ORDER BY Total_Sales DESC
LIMIT 10;

-- 8. Order Status Analysis
SELECT
    Order_Status,
    COUNT(*) AS Total_Orders,
    ROUND(SUM(Sales), 2) AS Total_Sales,
    ROUND(SUM(Profit), 2) AS Total_Profit
FROM sales
GROUP BY Order_Status
ORDER BY Total_Orders DESC;

-- 9. Discount Analysis
SELECT
    Discount,
    COUNT(*) AS Total_Orders,
    ROUND(AVG(Sales), 2) AS Average_Sales,
    ROUND(AVG(Profit), 2) AS Average_Profit
FROM sales
GROUP BY Discount
ORDER BY Discount;

-- 10. Top 10 Products by Profit
SELECT
    Product_Name,
    ROUND(SUM(Profit), 2) AS Total_Profit
FROM sales
GROUP BY Product_Name
ORDER BY Total_Profit DESC
LIMIT 10;
