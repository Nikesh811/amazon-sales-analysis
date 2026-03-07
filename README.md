# 🛒 Amazon Sales Data Analysis

An end-to-end data analysis project on **100,000 Amazon orders** across 5 countries using **Python, MySQL and Power BI**.

---

## 📊 Dashboard Preview

![Dashboard](screenshots/Amazon%20data%20analysis%20dashboard.pdf)

---

## 📌 Project Overview

This project analyzes Amazon e-commerce sales data to uncover key business insights around revenue performance, 
product trends, customer behavior, order fulfillment, and country-wise sales. 
The project covers the complete data analyst pipeline — from raw dirty data to an interactive dashboard.

---

## 🛠️ Tools & Technologies

| Tool | Purpose |
|------|---------|
| Python (Pandas, Matplotlib, Seaborn) | Data cleaning & Exploratory Data Analysis |
| MySQL | Business queries & SQL analysis |
| Power BI | Interactive dashboard & visualizations |
| GitHub | Version control & portfolio |

---

## 📂 Dataset

| Property | Details |
|----------|---------|
| Total Records | 100,000 orders |
| Total Columns | 20 |
| Date Range | January 2020 — December 2024 |
| Countries | India, United States, Canada, Australia, United Kingdom |
| Categories | Electronics, Home & Kitchen, Clothing, Sports & Outdoors, Toys & Games, Books |

---

## 📁 Repository Structure

```
amazon-sales-analysis/
│
├── working.py                        # Python data cleaning & EDA
├── queries.sql                       # All MySQL queries
├── cleaned_amazon.csv                # Cleaned dataset (exported from Python)
├── Amazon data analysis.pbix         # Power BI dashboard file
├── screenshots/
│   ├── Amazon data analysis dashboard.pdf
│   ├── Total revenue.png
│   ├── Revenue by Category.png
│   ├── Monthly Sales Trend.png
│   ├── Top 10 Best Selling Products.png
│   ├── Payment Method Popularity.png
│   ├── Top 10 Customers by Spend.png
│   ├── Cancellation Rate by Category.png
│   ├── Revenue by Country.png
│   └── Running Total Revenue by Month.png
└── README.md
```

---

## 🔄 Project Steps

### Step 1 — Data Cleaning (Python)
- Identified and fixed **category mismatches** across 100,000 rows (e.g. Drone labeled as Books, Microphone as Home & Kitchen)
- Built keyword-based category mapping function to correctly assign all products
- Standardized `ProductName` and `Category` columns (strip, lowercase, title case)
- Parsed `OrderDate` to proper datetime format
- Verified **zero nulls and zero duplicate rows**
- Exported cleaned data to `cleaned_amazon.csv`

### Step 2 — Exploratory Data Analysis (Python)
- Product distribution by category
- Total sales revenue by category
- Top selling products by quantity
- Payment method distribution
- Country wise sales comparison using bar charts

### Step 3 — SQL Analysis (MySQL)
- Imported cleaned CSV into MySQL database
- Wrote **9 business queries** covering revenue, trends, customer behavior and performance
- Used **Window Functions** (Running Total with `SUM OVER ORDER BY`)
- Used **Conditional Aggregation** (`CASE WHEN` inside `SUM`) for cancellation rate analysis

### Step 4 — Power BI Dashboard
- Loaded `cleaned_amazon.csv` into Power BI Desktop
- Built a **single page interactive dashboard** with 9 visuals
- Added **Country slicer** for dynamic filtering across all visuals

---

## 🔍 SQL Queries Covered

| # | Query | Technique Used |
|---|-------|---------------|
| 1 | Total Revenue, Orders, Avg Order Value | Aggregation |
| 2 | Revenue by Category | GROUP BY, ORDER BY |
| 3 | Revenue by Country | GROUP BY, ORDER BY |
| 4 | Monthly Sales Trend | DATE_FORMAT, GROUP BY |
| 5 | Top 10 Best Selling Products | GROUP BY, LIMIT |
| 6 | Payment Method Popularity | GROUP BY |
| 7 | Top 10 Customers by Spend | GROUP BY, LIMIT |
| 8 | Cancellation Rate by Category | CASE WHEN, Conditional Aggregation |
| 9 | Running Total Revenue by Month | Window Function (SUM OVER) |

---

## 📊 SQL Query Screenshots

### Total Revenue Overview
![Total Revenue](screenshots/Total%20revenue.png)

### Revenue by Category
![Revenue by Category](screenshots/Revenue%20by%20Category.png)

### Monthly Sales Trend
![Monthly Trend](screenshots/Monthly%20Sales%20Trend.png)

### Top 10 Best Selling Products
![Top Products](screenshots/Top%2010%20Best%20Selling%20Products.png)

### Cancellation Rate by Category
![Cancellation Rate](screenshots/Cancellation%20Rate%20by%20Category.png)

### Running Total Revenue by Month (Window Function)
![Running Total](screenshots/Running%20Total%20Revenue%20by%20Month.png)

### Revenue by Country
![Country Revenue](screenshots/Revenue%20by%20Country.png)

### Payment Method Popularity
![Payment Method](screenshots/Payment%20Method%20Popularity.png)

### Top 10 Customers by Spend
![Top Customers](screenshots/Top%2010%20Customers%20by%20Spend.png)

---

## 💡 Key Business Insights

- 📦 **Electronics dominates** with 54,135 orders (54% of total) — highest selling category by revenue
- 💰 **Total Revenue: $91.82M** across 100,000 orders with average order value of **$918.26**
- ✅ **74.6% of orders successfully delivered** — strong fulfillment performance
- ❌ **Cancellation rate is only 3%** (3,028 orders) — healthy for e-commerce
- 💳 **Credit Card is the most popular payment method** (35,038 orders / 35%)
- 🛍️ **LED Desk Lamp, Water Bottle and Memory Card** are the top 3 best selling products by quantity
- 📈 Sales data spans **5 years (2020–2024)** showing long-term growth trends

---

## 🚀 How to Run This Project

**Python Analysis:**
```bash
git clone https://github.com/Nikesh811/amazon-sales-analysis.git
cd amazon-sales-analysis
pip install pandas matplotlib seaborn
python working.py
```

**SQL Analysis:**
1. Open MySQL Workbench
2. Create database: `CREATE DATABASE amazon_analysis;`
3. Import `cleaned_amazon.csv` into `orders` table
4. Run queries from `queries.sql`

**Power BI Dashboard:**
1. Open `Amazon data analysis.pbix` in Power BI Desktop
2. Refresh data source pointing to `cleaned_amazon.csv`

