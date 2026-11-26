
import pandas as pd
import sqlite3
from pathlib import Path

# Find the main project folder
project_folder = Path(__file__).resolve().parent.parent

# Excel file paths
customers_file = project_folder / "data" / "customers (1).xlsx"
orders_file = project_folder / "data" / "orders.xlsx"

# Database path
database_file = project_folder / "database" / "sales.db"

# Read Excel files
print("Reading Excel files...")

customers = pd.read_excel(customers_file)
orders = pd.read_excel(orders_file)

print("Excel files read successfully!")

# Basic data validation
if customers["Customer_ID"].duplicated().any():
    raise ValueError("Duplicate Customer_ID found!")

if orders["Order_ID"].duplicated().any():
    raise ValueError("Duplicate Order_ID found!")

if not orders["Customer_ID"].isin(customers["Customer_ID"]).all():
    raise ValueError("Some orders have unknown Customer_ID values!")

# Connect to SQLite database
connection = sqlite3.connect(database_file)

try:
    # Enable foreign key validation
    connection.execute("PRAGMA foreign_keys = ON")

    # Check whether data has already been loaded
    customer_count = connection.execute(
        "SELECT COUNT(*) FROM customers"
    ).fetchone()[0]

    order_count = connection.execute(
        "SELECT COUNT(*) FROM orders"
    ).fetchone()[0]

    if customer_count > 0 or order_count > 0:
        raise ValueError(
            "Database already contains data. "
            "Do not load the same Excel files twice."
        )

    # Load customers first
    customers.to_sql(
        "customers",
        connection,
        if_exists="append",
        index=False
    )

    print("Customer data loaded successfully!")

    # Load orders after customers
    orders.to_sql(
        "orders",
        connection,
        if_exists="append",
        index=False
    )

    print("Order data loaded successfully!")

    # Verify records
    customer_count = connection.execute(
        "SELECT COUNT(*) FROM customers"
    ).fetchone()[0]

    order_count = connection.execute(
        "SELECT COUNT(*) FROM orders"
    ).fetchone()[0]

    print("\n========== DATABASE SUMMARY ==========")
    print("Total customers:", customer_count)
    print("Total orders:", order_count)

    print("\nData loading completed successfully!")

except Exception:
    connection.rollback()
    raise

finally:
    connection.close()
