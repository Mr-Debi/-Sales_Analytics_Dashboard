import sqlite3
import pandas as pd
from pathlib import Path

# Find the project folder
project_folder = Path(__file__).resolve().parent.parent

# Database location
database_path = project_folder / "database" / "sales.db"

# Connect to database
connection = sqlite3.connect(database_path)

# SQL query to calculate sales metrics
kpi_query = """
SELECT
    COALESCE(SUM(Net_Amount_INR), 0) AS total_net_revenue,

    COUNT(DISTINCT Order_ID) AS total_orders,

    COUNT(DISTINCT Customer_ID) AS unique_customers,

    ROUND(
        COALESCE(SUM(Net_Amount_INR), 0) * 1.0 /
        NULLIF(
            COUNT(DISTINCT CASE
                WHEN Order_Status != 'Cancelled'
                THEN Order_ID
            END),
            0
        ),
        2
    ) AS average_order_value

FROM sales_view;
"""

# Execute SQL query
metrics = pd.read_sql_query(kpi_query, connection)

# Display results
print("\n========== SALES DASHBOARD METRICS ==========")

print("Total Net Revenue: ₹", metrics.loc[0, "total_net_revenue"])

print("Total Orders:", metrics.loc[0, "total_orders"])

print("Unique Customers:", metrics.loc[0, "unique_customers"])

print("Average Order Value: ₹", metrics.loc[0, "average_order_value"])

connection.close()

print("\nSales metrics calculated successfully!")