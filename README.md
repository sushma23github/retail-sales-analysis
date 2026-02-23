# 🛒 Retail Sales Analysis — SQL + Power BI

> **End-to-End Data Analysis Project** | SQL · SQLite · Python · Power BI

[![Python](https://img.shields.io/badge/Python-3.10+-blue.svg)](https://www.python.org/)
[![SQL](https://img.shields.io/badge/SQL-SQLite-lightgrey.svg)](https://www.sqlite.org/)
[![PowerBI](https://img.shields.io/badge/Power%20BI-Dashboard-yellow.svg)](https://powerbi.microsoft.com/)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

---

## 📌 Project Overview

A complete retail sales analysis pipeline using **SQL** for data extraction and transformation, and **Power BI** for interactive visualization. The project covers 2 years of retail transactions (2022–2023) across 4 regions, 10 products, and 200 customers.

---

## 🗂️ Project Structure

```
retail_sales_analysis/
│
├── data/
│   └── retail_sales.db          # SQLite database (auto-generated)
│
├── queries/
│   └── analysis.sql             # All 8 SQL queries (readable format)
│
├── outputs/                     # Query results exported as CSVs
│   ├── 01_yearly_performance.csv
│   ├── 02_monthly_trend.csv
│   ├── 03_top_products.csv
│   ├── 04_revenue_by_region.csv
│   ├── 05_category_performance.csv
│   ├── 06_top_customers.csv
│   ├── 07_discount_analysis.csv
│   └── 08_window_running_total.csv
│
├── generate_database.py         # Creates SQLite DB with sample data
├── run_queries.py               # Runs all queries → exports CSVs
├── main.py                      # ▶ RUN THIS
├── POWERBI_SETUP.md             # Step-by-step Power BI guide
├── requirements.txt
└── README.md
```

---

## 🚀 How to Run

```bash
git clone https://github.com/sushma23github/retail-sales-analysis.git
cd retail-sales-analysis
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python main.py
```

Then follow `POWERBI_SETUP.md` to build the dashboard!

---

## 🔍 SQL Queries Covered

| # | Query | Concepts Used |
|---|-------|--------------|
| 1 | Yearly Revenue & Profit | GROUP BY, Aggregations, Calculated columns |
| 2 | Monthly Revenue Trend | strftime, DATE functions |
| 3 | Top Products by Revenue | JOIN, ORDER BY, LIMIT |
| 4 | Revenue by Region | JOIN, Subquery, Percentage |
| 5 | Category Performance | GROUP BY, Share % |
| 6 | Top Customers (CLV) | CTE (WITH clause), Multiple JOINs |
| 7 | Discount Impact | CASE WHEN, GROUP BY |
| 8 | Running Total & Rank | Window Functions (SUM OVER, RANK, AVG OVER) |

---

## 📊 Database Schema

```
regions    → region_id, region_name, country
products   → product_id, product_name, category, unit_price, cost_price
customers  → customer_id, customer_name, email, region_id, join_date
sales      → sale_id, customer_id, product_id, region_id, sale_date,
             quantity, unit_price, discount_pct, total_amount
```

---

## 📈 Key Insights

- **2 years** of retail transactions (2022–2023)
- **200 customers** across 4 US regions
- **10 products** across 3 categories (Electronics, Furniture, Stationery)
- Advanced SQL: CTEs, Window Functions, Subqueries, CASE WHEN

---

## 🛠️ Tech Stack

| Tool | Purpose |
|------|---------|
| Python + Pandas | Data generation & query export |
| SQLite | Lightweight database (no install needed) |
| SQL | Data analysis & transformation |
| Power BI | Interactive dashboard |

---

## 👩‍💻 Author

**Sushma Palli**
- GitHub: [@sushma23github](https://github.com/sushma23github)

---

## 📄 License
MIT License
