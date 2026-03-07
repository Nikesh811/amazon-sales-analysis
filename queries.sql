-- To create database

CREATE DATABASE amazon_analysis;
USE amazon_analysis;

CREATE TABLE orders (
    OrderID VARCHAR(20),
    OrderDate DATE,
    CustomerID VARCHAR(20),
    CustomerName VARCHAR(100),
    ProductID VARCHAR(20),
    ProductName VARCHAR(100),
    Category VARCHAR(50),
    Brand VARCHAR(50),
    Quantity INT,
    UnitPrice DECIMAL(10,2),
    Discount DECIMAL(5,2),
    Tax DECIMAL(10,2),
    ShippingCost DECIMAL(10,2),
    TotalAmount DECIMAL(10,2),
    PaymentMethod VARCHAR(50),
    OrderStatus VARCHAR(50),
    City VARCHAR(50),
    State VARCHAR(10),
    Country VARCHAR(50),
    SellerID VARCHAR(20)
);

-- Total revenue, orders, avg order value

select count(*) as Total_order,
round(sum(TotalAmount),2) as Revenue,
round(avg(TotalAmount),2) as Avg_order_value
from orders;

-- Revenue by Category

select Category,
    count(*) as total_orders,
    round(sum(TotalAmount), 2) as total_revenue
from orders
group by Category
order by total_revenue DESC;

-- Revenue by Country

select Country,
	count(*) as total_orders,
    round(sum(TotalAmount),2) as revenue
from orders
group by Country
order by revenue desc;

-- Monthly Sales Trend

select 
	date_format(OrderDate, '%y-%m') as month_data,
    round(sum(TotalAmount),2) as monthly_revenue,
    count(*) as total_order
from orders
group by month_data
order by month_data;

-- Top 10 Best Selling Products (by quantity)

select ProductName, Category,
	sum(Quantity) as total_quantity,
	round(sum(TotalAmount),2) as revenue
from orders
group by ProductName, Category
order by total_quantity desc
limit 10;

-- Payment Method Popularity

select PaymentMethod,
	round(sum(TotalAmount),2) as revenue,
    count(*) as total_order
from orders
group by PaymentMethod
order by total_order desc;

-- Top 10 Customers by Spend

select CustomerName, CustomerID,
	count(*) as total_order,
    round(sum(TotalAmount),2) as total_spent
from orders
group by CustomerName, CustomerID
order by total_spent desc
limit 10;

-- Cancellation Rate by Category

select Category,
	count(*) as total_orders,
    sum(case when
			OrderStatus = 'Cancelled'
            then 1 
            else 0
            end) as cancelled,
	round(sum(case when
			OrderStatus = 'Cancelled'
            then 1 
            else 0
            end) * 100 / count(*),2) as cancel_rate
    from orders
    group by Category
    order by cancel_rate desc;

-- Running Total Revenue by Month

SELECT 
    DATE_FORMAT(OrderDate, '%Y-%m') AS month,
    ROUND(SUM(TotalAmount), 2) AS monthly_revenue,
    ROUND(SUM(SUM(TotalAmount)) OVER (ORDER BY DATE_FORMAT(OrderDate, '%Y-%m')), 2) AS running_total
FROM orders
GROUP BY month
ORDER BY month;

