# 📊 Power BI Dashboard Setup Guide

Follow these steps after running `python main.py`

---

## Step 1 — Open Power BI Desktop
Download free from: https://powerbi.microsoft.com/desktop

---

## Step 2 — Import all CSV files

1. Click **Get Data** → **Text/CSV**
2. Import each file from the `outputs/` folder:
   - `01_yearly_performance.csv`
   - `02_monthly_trend.csv`
   - `03_top_products.csv`
   - `04_revenue_by_region.csv`
   - `05_category_performance.csv`
   - `06_top_customers.csv`
   - `07_discount_analysis.csv`
   - `08_window_running_total.csv`

---

## Step 3 — Build these 6 visuals

| Visual | Data File | Chart Type |
|--------|-----------|------------|
| Revenue by Year | 01_yearly_performance | Card + Bar Chart |
| Monthly Revenue Trend | 02_monthly_trend | Line Chart |
| Top Products | 03_top_products | Horizontal Bar |
| Revenue by Region | 04_revenue_by_region | Map or Donut |
| Category Performance | 05_category_performance | Pie Chart |
| Discount Impact | 07_discount_analysis | Clustered Bar |

---

## Step 4 — Add Slicers (filters)
- Year slicer (from 02_monthly_trend)
- Region slicer (from 04_revenue_by_region)
- Category slicer (from 05_category_performance)

---

## Step 5 — Add KPI Cards
From `01_yearly_performance`:
- Total Revenue
- Gross Profit
- Total Orders
- Profit Margin %

---

## Step 6 — Save as .pbix and add screenshot to GitHub
Save your Power BI file as `retail_dashboard.pbix`
Take a screenshot and save as `outputs/powerbi_dashboard.png`
