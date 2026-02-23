import sqlite3
import pandas as pd
import numpy as np
import os

os.makedirs("data", exist_ok=True)

np.random.seed(42)

def generate_database():
    conn = sqlite3.connect("data/retail_sales.db")
    cursor = conn.cursor()

    # ── Drop tables if exist ──
    cursor.executescript("""
        DROP TABLE IF EXISTS sales;
        DROP TABLE IF EXISTS products;
        DROP TABLE IF EXISTS customers;
        DROP TABLE IF EXISTS regions;
    """)

    # ── Table 1: Regions ──
    cursor.execute("""
        CREATE TABLE regions (
            region_id   INTEGER PRIMARY KEY,
            region_name TEXT NOT NULL,
            country     TEXT NOT NULL
        )
    """)
    regions = [(1,'North','USA'),(2,'South','USA'),(3,'East','USA'),(4,'West','USA')]
    cursor.executemany("INSERT INTO regions VALUES (?,?,?)", regions)

    # ── Table 2: Products ──
    cursor.execute("""
        CREATE TABLE products (
            product_id       INTEGER PRIMARY KEY,
            product_name     TEXT NOT NULL,
            category         TEXT NOT NULL,
            unit_price       REAL NOT NULL,
            cost_price       REAL NOT NULL
        )
    """)
    products = [
        (1,  'Laptop Pro',        'Electronics',  1200.00, 800.00),
        (2,  'Wireless Mouse',    'Electronics',    25.00,  10.00),
        (3,  'USB-C Hub',         'Electronics',    45.00,  20.00),
        (4,  'Office Chair',      'Furniture',     350.00, 180.00),
        (5,  'Standing Desk',     'Furniture',     499.00, 250.00),
        (6,  'Notebook Set',      'Stationery',     12.00,   4.00),
        (7,  'Pen Pack',          'Stationery',      8.00,   2.00),
        (8,  'Monitor 27"',       'Electronics',   399.00, 220.00),
        (9,  'Desk Lamp',         'Furniture',      49.00,  20.00),
        (10, 'Mechanical Keyboard','Electronics',   129.00,  60.00),
    ]
    cursor.executemany("INSERT INTO products VALUES (?,?,?,?,?)", products)

    # ── Table 3: Customers ──
    cursor.execute("""
        CREATE TABLE customers (
            customer_id   INTEGER PRIMARY KEY,
            customer_name TEXT NOT NULL,
            email         TEXT NOT NULL,
            region_id     INTEGER,
            join_date     TEXT,
            FOREIGN KEY (region_id) REFERENCES regions(region_id)
        )
    """)
    first = ['James','Maria','John','Sarah','David','Emma','Michael','Olivia','Robert','Sofia']
    last  = ['Smith','Johnson','Williams','Brown','Jones','Garcia','Miller','Davis','Wilson','Moore']
    customers = []
    for i in range(1, 201):
        fn = np.random.choice(first)
        ln = np.random.choice(last)
        email = f"{fn.lower()}.{ln.lower()}{i}@email.com"
        region = np.random.randint(1, 5)
        year   = np.random.randint(2020, 2023)
        month  = np.random.randint(1, 13)
        day    = np.random.randint(1, 28)
        customers.append((i, f"{fn} {ln}", email, region, f"{year}-{month:02d}-{day:02d}"))
    cursor.executemany("INSERT INTO customers VALUES (?,?,?,?,?)", customers)

    # ── Table 4: Sales ──
    cursor.execute("""
        CREATE TABLE sales (
            sale_id      INTEGER PRIMARY KEY,
            customer_id  INTEGER,
            product_id   INTEGER,
            region_id    INTEGER,
            sale_date    TEXT,
            quantity     INTEGER,
            unit_price   REAL,
            discount_pct REAL,
            total_amount REAL,
            FOREIGN KEY (customer_id) REFERENCES customers(customer_id),
            FOREIGN KEY (product_id)  REFERENCES products(product_id),
            FOREIGN KEY (region_id)   REFERENCES regions(region_id)
        )
    """)

    sales = []
    dates = pd.date_range('2022-01-01', '2023-12-31', freq='D')
    sale_id = 1
    for date in dates:
        n_sales = np.random.randint(3, 12)
        for _ in range(n_sales):
            cust_id    = np.random.randint(1, 201)
            prod_id    = np.random.randint(1, 11)
            region_id  = np.random.randint(1, 5)
            qty        = np.random.randint(1, 6)
            price = {p[0]: p[3] for p in products}[prod_id]
            discount   = np.random.choice([0, 0, 0, 5, 10, 15])
            total      = round(qty * price * (1 - discount/100), 2)
            sales.append((sale_id, cust_id, prod_id, region_id,
                          date.strftime('%Y-%m-%d'), qty, price, discount, total))
            sale_id += 1

    cursor.executemany("INSERT INTO sales VALUES (?,?,?,?,?,?,?,?,?)", sales)
    conn.commit()

    print("=" * 60)
    print("STEP 1: Database Created")
    print("=" * 60)
    print(f"✅ Database  : data/retail_sales.db")
    print(f"✅ Tables    : regions, products, customers, sales")
    print(f"✅ Sales rows: {len(sales):,}")
    print(f"✅ Customers : 200")
    print(f"✅ Products  : 10")
    print(f"✅ Date range: 2022-01-01 to 2023-12-31\n")

    conn.close()

if __name__ == "__main__":
    generate_database()
