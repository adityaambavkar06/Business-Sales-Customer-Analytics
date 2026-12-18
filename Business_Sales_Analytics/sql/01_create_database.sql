
-- Business Sales & Customer Analytics Project
-- File 01: Database and Table Creation

CREATE DATABASE IF NOT EXISTS business_sales_analytics;

USE business_sales_analytics;

-- Create Sales Table

CREATE TABLE IF NOT EXISTS sales (
    Order_ID VARCHAR(20) PRIMARY KEY,
    Order_Date DATE,
    Ship_Date DATE,
    Customer_ID VARCHAR(20),
    Customer_Name VARCHAR(100),
    Gender VARCHAR(20),
    Age INT,
    Customer_Segment VARCHAR(50),
    City VARCHAR(50),
    State VARCHAR(50),
    Region VARCHAR(30),
    Product_ID VARCHAR(20),
    Product_Name VARCHAR(100),
    Category VARCHAR(50),
    Sub_Category VARCHAR(50),
    Quantity INT,
    Unit_Price DECIMAL(12,2),
    Unit_Cost DECIMAL(12,2),
    Discount DECIMAL(5,2),
    Sales DECIMAL(14,2),
    Cost DECIMAL(14,2),
    Profit DECIMAL(14,2),
    Payment_Mode VARCHAR(50),
    Order_Status VARCHAR(30),
    Sales_Channel VARCHAR(50)
);

-- Verify Database and Table

SHOW DATABASES;

SHOW TABLES;

DESCRIBE sales;
