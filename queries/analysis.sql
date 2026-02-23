-- ============================================================
-- queries/analysis.sql
-- Retail Sales Analysis — 8 SQL Queries
-- Run these in any SQLite viewer or via run_queries.py
-- ============================================================


-- ============================================================
-- QUERY 1: Total Revenue & Profit by Year
-- Shows overall business performance year over year
-- ============================================================
SELECT
    strftime('%Y', s.sale_date)          AS year,
    COUNT(DISTINCT s.sale_id)            AS total_orders,
    COUNT(DISTINCT s.customer_id)        AS unique_customers,
    SUM(s.quantity)                      AS units_sold,
    ROUND(SUM(s.total_amount), 2)        AS total_revenue,
    ROUND(SUM(s.quantity * p.cost_price), 2)          AS total_cost,
    ROUND(SUM(s.total_amount) - SUM(s.quantity * p.cost_price), 2) AS gross_profit,
    ROUND(
        (SUM(s.total_amount) - SUM(s.quantity * p.cost_price))
        / SUM(s.total_amount) * 100, 1
    )                                    AS profit_margin_pct
FROM sales s
JOIN products p ON s.product_id = p.product_id
GROUP BY year
ORDER BY year;


-- ============================================================
-- QUERY 2: Monthly Revenue Trend (2022 vs 2023)
-- Perfect for time series chart in Power BI
-- ============================================================
SELECT
    strftime('%Y', sale_date)            AS year,
    strftime('%m', sale_date)            AS month_num,
    strftime('%Y-%m', sale_date)         AS year_month,
    ROUND(SUM(total_amount), 2)          AS monthly_revenue,
    COUNT(DISTINCT sale_id)              AS orders,
    ROUND(AVG(total_amount), 2)          AS avg_order_value
FROM sales
GROUP BY year_month
ORDER BY year_month;


-- ============================================================
-- QUERY 3: Top 10 Products by Revenue
-- Identifies best-selling products
-- ============================================================
SELECT
    p.product_name,
    p.category,
    p.unit_price,
    SUM(s.quantity)                      AS units_sold,
    ROUND(SUM(s.total_amount), 2)        AS total_revenue,
    ROUND(SUM(s.quantity * p.cost_price), 2)          AS total_cost,
    ROUND(SUM(s.total_amount) - SUM(s.quantity * p.cost_price), 2) AS gross_profit,
    ROUND(
        (SUM(s.total_amount) - SUM(s.quantity * p.cost_price))
        / SUM(s.total_amount) * 100, 1
    )                                    AS profit_margin_pct
FROM sales s
JOIN products p ON s.product_id = p.product_id
GROUP BY p.product_id
ORDER BY total_revenue DESC
LIMIT 10;


-- ============================================================
-- QUERY 4: Revenue by Region
-- Compares performance across geographic regions
-- ============================================================
SELECT
    r.region_name,
    r.country,
    COUNT(DISTINCT s.customer_id)        AS unique_customers,
    COUNT(DISTINCT s.sale_id)            AS total_orders,
    SUM(s.quantity)                      AS units_sold,
    ROUND(SUM(s.total_amount), 2)        AS total_revenue,
    ROUND(SUM(s.total_amount) / COUNT(DISTINCT s.sale_id), 2) AS avg_order_value,
    ROUND(
        SUM(s.total_amount) * 100.0 /
        (SELECT SUM(total_amount) FROM sales), 1
    )                                    AS revenue_share_pct
FROM sales s
JOIN regions r ON s.region_id = r.region_id
GROUP BY r.region_id
ORDER BY total_revenue DESC;


-- ============================================================
-- QUERY 5: Revenue by Product Category
-- Shows which categories drive the most revenue
-- ============================================================
SELECT
    p.category,
    COUNT(DISTINCT p.product_id)         AS num_products,
    SUM(s.quantity)                      AS units_sold,
    ROUND(SUM(s.total_amount), 2)        AS total_revenue,
    ROUND(AVG(s.total_amount), 2)        AS avg_sale_value,
    ROUND(
        SUM(s.total_amount) * 100.0 /
        (SELECT SUM(total_amount) FROM sales), 1
    )                                    AS category_share_pct
FROM sales s
JOIN products p ON s.product_id = p.product_id
GROUP BY p.category
ORDER BY total_revenue DESC;


-- ============================================================
-- QUERY 6: Top 10 Customers by Lifetime Value (CLV)
-- Identifies most valuable customers using CTE
-- ============================================================
WITH customer_stats AS (
    SELECT
        s.customer_id,
        c.customer_name,
        r.region_name,
        COUNT(DISTINCT s.sale_id)        AS total_orders,
        SUM(s.quantity)                  AS total_units,
        ROUND(SUM(s.total_amount), 2)    AS lifetime_value,
        ROUND(AVG(s.total_amount), 2)    AS avg_order_value,
        MIN(s.sale_date)                 AS first_purchase,
        MAX(s.sale_date)                 AS last_purchase
    FROM sales s
    JOIN customers c ON s.customer_id = c.customer_id
    JOIN regions r   ON s.region_id   = r.region_id
    GROUP BY s.customer_id
)
SELECT
    customer_name,
    region_name,
    total_orders,
    total_units,
    lifetime_value,
    avg_order_value,
    first_purchase,
    last_purchase
FROM customer_stats
ORDER BY lifetime_value DESC
LIMIT 10;


-- ============================================================
-- QUERY 7: Discount Impact Analysis
-- Analyzes how discounts affect revenue and volume
-- ============================================================
SELECT
    CASE
        WHEN discount_pct = 0  THEN '0% - No Discount'
        WHEN discount_pct = 5  THEN '5% Discount'
        WHEN discount_pct = 10 THEN '10% Discount'
        ELSE '15% Discount'
    END                                  AS discount_tier,
    COUNT(DISTINCT sale_id)              AS total_orders,
    SUM(quantity)                        AS units_sold,
    ROUND(SUM(total_amount), 2)          AS total_revenue,
    ROUND(AVG(quantity), 2)              AS avg_qty_per_order,
    ROUND(AVG(total_amount), 2)          AS avg_order_value
FROM sales
GROUP BY discount_pct
ORDER BY discount_pct;


-- ============================================================
-- QUERY 8: Window Function — Running Total & Monthly Rank
-- Advanced SQL: cumulative revenue and month ranking
-- ============================================================
WITH monthly_revenue AS (
    SELECT
        strftime('%Y-%m', sale_date)     AS year_month,
        strftime('%Y', sale_date)        AS year,
        ROUND(SUM(total_amount), 2)      AS monthly_revenue
    FROM sales
    GROUP BY year_month
)
SELECT
    year_month,
    year,
    monthly_revenue,
    ROUND(
        SUM(monthly_revenue) OVER (ORDER BY year_month), 2
    )                                    AS running_total,
    ROUND(
        AVG(monthly_revenue) OVER (
            ORDER BY year_month ROWS BETWEEN 2 PRECEDING AND CURRENT ROW
        ), 2
    )                                    AS rolling_3m_avg,
    RANK() OVER (
        PARTITION BY year ORDER BY monthly_revenue DESC
    )                                    AS rank_in_year
FROM monthly_revenue
ORDER BY year_month;
