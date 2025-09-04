-- Schema for MySQL
CREATE TABLE IF NOT EXISTS Sales_Data (
    OrderID INT,
    Date DATE,
    Product VARCHAR(50),
    Category VARCHAR(50),
    CustomerID INT,
    Region VARCHAR(20),
    Quantity INT,
    SalesAmount DECIMAL(10,2)
);

-- Load CSV (adjust path & permissions as needed)
-- LOCAL option requires 'local_infile=1' and client permission
LOAD DATA LOCAL INFILE 'Sales_Data.csv'
INTO TABLE Sales_Data
FIELDS TERMINATED BY ','
ENCLOSED BY '"'
LINES TERMINATED BY '\n'
IGNORE 1 LINES
(OrderID, @DateStr, Product, Category, CustomerID, Region, Quantity, SalesAmount)
SET Date = STR_TO_DATE(@DateStr, '%Y-%m-%d');

-- 1) Total sales by region
SELECT Region, SUM(SalesAmount) AS TotalSales
FROM Sales_Data
GROUP BY Region
ORDER BY TotalSales DESC;

-- 2) Top 5 products by revenue
SELECT Product, SUM(SalesAmount) AS Revenue
FROM Sales_Data
GROUP BY Product
ORDER BY Revenue DESC
LIMIT 5;

-- 3) Monthly sales trend
SELECT DATE_FORMAT(Date, '%Y-%m') AS Month, SUM(SalesAmount) AS MonthlySales
FROM Sales_Data
GROUP BY Month
ORDER BY Month;

-- 4) Repeat customers (> 5 orders)
SELECT CustomerID, COUNT(OrderID) AS Orders
FROM Sales_Data
GROUP BY CustomerID
HAVING Orders > 5
ORDER BY Orders DESC;