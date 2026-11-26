
import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).resolve().parents[1] / "database" / "sales.db"

def main():
    if not DB_PATH.exists():
        print(f"ERROR: Database not found: {DB_PATH}")
        return

    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row

    try:
        cursor = conn.cursor()

        print("\n===== SALES DASHBOARD VALIDATION =====\n")

        # Check database tables and views
        objects = cursor.execute("""
            SELECT name, type
            FROM sqlite_master
            WHERE type IN ('table', 'view')
            ORDER BY type, name
        """).fetchall()

        print("DATABASE OBJECTS:")
        for obj in objects:
            print(f"{obj['type']}: {obj['name']}")

        # Check sales view
        view_exists = cursor.execute("""
            SELECT COUNT(*)
            FROM sqlite_master
            WHERE type = 'view' AND name = 'sales_view'
        """).fetchone()[0]

        if not view_exists:
            print("\nFAIL: sales_view does not exist.")
            return

        # KPI validation
        result = cursor.execute("""
            SELECT
                COUNT(DISTINCT Order_ID) AS total_orders,
                COUNT(DISTINCT Customer_ID) AS unique_customers,
                COALESCE(SUM(Net_Amount_INR), 0) AS total_revenue,
                COUNT(DISTINCT CASE
                    WHEN Order_Status != 'Cancelled'
                    THEN Order_ID
                END) AS non_cancelled_orders
            FROM sales_view
        """).fetchone()

        total_revenue = result["total_revenue"]
        non_cancelled = result["non_cancelled_orders"]
        aov = total_revenue / non_cancelled if non_cancelled else 0

        print("\nKPI RESULTS:")
        print(f"Total Orders: {result['total_orders']}")
        print(f"Unique Customers: {result['unique_customers']}")
        print(f"Total Revenue: ₹{total_revenue:,.2f}")
        print(f"Non-cancelled Orders: {non_cancelled}")
        print(f"Average Order Value: ₹{aov:,.2f}")

        # Check duplicate order rows in joined view
        duplicates = cursor.execute("""
            SELECT COUNT(*)
            FROM (
                SELECT Order_ID
                FROM sales_view
                GROUP BY Order_ID
                HAVING COUNT(*) > 1
            )
        """).fetchone()[0]

        print("\nDATA QUALITY:")
        print(f"Duplicate Order IDs in sales_view: {duplicates}")

        # Check cancelled order amounts
        cancelled = cursor.execute("""
            SELECT COUNT(*)
            FROM sales_view
            WHERE Order_Status = 'Cancelled'
              AND COALESCE(Net_Amount_INR, 0) != 0
        """).fetchone()[0]

        print(f"Cancelled orders with non-zero revenue: {cancelled}")

        # Check orphan orders
        orphan_orders = cursor.execute("""
            SELECT COUNT(*)
            FROM orders o
            LEFT JOIN customers c
                ON o.Customer_ID = c.Customer_ID
            WHERE c.Customer_ID IS NULL
        """).fetchone()[0]

        print(f"Orders without a matching customer: {orphan_orders}")

        checks = [
            ("Expected order count", result["total_orders"] == 240),
            ("Expected revenue", round(total_revenue, 2) == 1159206),
            ("Expected unique customers", result["unique_customers"] == 59),
            ("Expected non-cancelled orders", non_cancelled == 204),
            ("No duplicate orders in sales_view", duplicates == 0),
            ("Cancelled orders have zero revenue", cancelled == 0),
            ("No orphan orders", orphan_orders == 0),
        ]

        print("\nVALIDATION SUMMARY:")
        for label, passed in checks:
            print(f"{'PASS' if passed else 'FAIL'}: {label}")

        print("\n======================================")

    finally:
        conn.close()


if __name__ == "__main__":
    main()
