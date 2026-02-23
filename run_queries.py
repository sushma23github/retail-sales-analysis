import sqlite3
import pandas as pd
import os

os.makedirs("outputs", exist_ok=True)

QUERIES = {
    "01_yearly_performance": """
        SELECT strftime('%Y', s.sale_date) AS year,
               COUNT(DISTINCT s.sale_id) AS total_orders,
               COUNT(DISTINCT s.customer_id) AS unique_customers,
               SUM(s.quantity) AS units_sold,
               ROUND(SUM(s.total_amount), 2) AS total_revenue,
               ROUND(SUM(s.quantity * p.cost_price), 2) AS total_cost,
               ROUND(SUM(s.total_amount) - SUM(s.quantity * p.cost_price), 2) AS gross_profit,
               ROUND((SUM(s.total_amount) - SUM(s.quantity * p.cost_price)) / SUM(s.total_amount) * 100, 1) AS profit_margin_pct
        FROM sales s JOIN products p ON s.product_id = p.product_id
        GROUP BY year ORDER BY year
    """,
    "02_monthly_trend": """
        SELECT strftime('%Y', sale_date) AS year,
               strftime('%Y-%m', sale_date) AS year_month,
               ROUND(SUM(total_amount), 2) AS monthly_revenue,
               COUNT(DISTINCT sale_id) AS orders,
               ROUND(AVG(total_amount), 2) AS avg_order_value
        FROM sales GROUP BY year_month ORDER BY year_month
    """,
    "03_top_products": """
        SELECT p.product_name, p.category, p.unit_price,
               SUM(s.quantity) AS units_sold,
               ROUND(SUM(s.total_amount), 2) AS total_revenue,
               ROUND(SUM(s.total_amount) - SUM(s.quantity * p.cost_price), 2) AS gross_profit,
               ROUND((SUM(s.total_amount) - SUM(s.quantity * p.cost_price)) / SUM(s.total_amount) * 100, 1) AS profit_margin_pct
        FROM sales s JOIN products p ON s.product_id = p.product_id
        GROUP BY p.product_id ORDER BY total_revenue DESC
    """,
    "04_revenue_by_region": """
        SELECT r.region_name, COUNT(DISTINCT s.customer_id) AS unique_customers,
               COUNT(DISTINCT s.sale_id) AS total_orders,
               ROUND(SUM(s.total_amount), 2) AS total_revenue,
               ROUND(SUM(s.total_amount) * 100.0 / (SELECT SUM(total_amount) FROM sales), 1) AS revenue_share_pct
        FROM sales s JOIN regions r ON s.region_id = r.region_id
        GROUP BY r.region_id ORDER BY total_revenue DESC
    """,
    "05_category_performance": """
        SELECT p.category, SUM(s.quantity) AS units_sold,
               ROUND(SUM(s.total_amount), 2) AS total_revenue,
               ROUND(SUM(s.total_amount) * 100.0 / (SELECT SUM(total_amount) FROM sales), 1) AS category_share_pct
        FROM sales s JOIN products p ON s.product_id = p.product_id
        GROUP BY p.category ORDER BY total_revenue DESC
    """,
    "06_top_customers": """
        WITH customer_stats AS (
            SELECT s.customer_id, c.customer_name, r.region_name,
                   COUNT(DISTINCT s.sale_id) AS total_orders,
                   ROUND(SUM(s.total_amount), 2) AS lifetime_value,
                   ROUND(AVG(s.total_amount), 2) AS avg_order_value,
                   MIN(s.sale_date) AS first_purchase,
                   MAX(s.sale_date) AS last_purchase
            FROM sales s
            JOIN customers c ON s.customer_id = c.customer_id
            JOIN regions r ON s.region_id = r.region_id
            GROUP BY s.customer_id
        )
        SELECT * FROM customer_stats ORDER BY lifetime_value DESC LIMIT 10
    """,
    "07_discount_analysis": """
        SELECT CASE WHEN discount_pct = 0 THEN '0% No Discount'
                    WHEN discount_pct = 5 THEN '5% Discount'
                    WHEN discount_pct = 10 THEN '10% Discount'
                    ELSE '15% Discount' END AS discount_tier,
               COUNT(DISTINCT sale_id) AS total_orders,
               SUM(quantity) AS units_sold,
               ROUND(SUM(total_amount), 2) AS total_revenue,
               ROUND(AVG(total_amount), 2) AS avg_order_value
        FROM sales GROUP BY discount_pct ORDER BY discount_pct
    """,
    "08_window_running_total": """
        WITH monthly_revenue AS (
            SELECT strftime('%Y-%m', sale_date) AS year_month,
                   strftime('%Y', sale_date) AS year,
                   ROUND(SUM(total_amount), 2) AS monthly_revenue
            FROM sales GROUP BY year_month
        )
        SELECT year_month, year, monthly_revenue,
               ROUND(SUM(monthly_revenue) OVER (ORDER BY year_month), 2) AS running_total,
               ROUND(AVG(monthly_revenue) OVER (ORDER BY year_month ROWS BETWEEN 2 PRECEDING AND CURRENT ROW), 2) AS rolling_3m_avg,
               RANK() OVER (PARTITION BY year ORDER BY monthly_revenue DESC) AS rank_in_year
        FROM monthly_revenue ORDER BY year_month
    """,
}

def run_all_queries():
    print("=" * 60)
    print("STEP 2: Running SQL Queries")
    print("=" * 60)

    conn = sqlite3.connect("data/retail_sales.db")

    for name, query in QUERIES.items():
        df = pd.read_sql_query(query, conn)
        path = f"outputs/{name}.csv"
        df.to_csv(path, index=False)
        print(f"✅ {name:<35} → {len(df)} rows → {path}")

    conn.close()
    print(f"\n✅ All {len(QUERIES)} queries exported to outputs/ folder")
    print("✅ Open outputs/*.csv files in Power BI for visualization!\n")

if __name__ == "__main__":
    run_all_queries()
