# =============================================================
# main.py — Retail Sales Analysis
# Run: python main.py
# =============================================================

from generate_database import generate_database
from run_queries       import run_all_queries

def main():
    print("\n" + "🛒 " * 20)
    print("   RETAIL SALES ANALYSIS — SQL + POWER BI")
    print("🛒 " * 20 + "\n")

    # STEP 1: Generate SQLite database
    generate_database()

    # STEP 2: Run all 8 SQL queries → export CSVs
    run_all_queries()

if __name__ == "__main__":
    main()
