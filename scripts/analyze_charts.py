
import sqlite3
import pandas as pd
from pathlib import Path

# Project paths
project_folder = Path(__file__).resolve().parent.parent
database_path = project_folder / "database" / "sales.db"

# Create output folder
output_folder = project_folder / "outputs"
output_folder.mkdir(exist_ok=True)

# Connect database
connection = sqlite3.connect(database_path)

# 1. Monthly Revenue Trend
monthly_query = """
SELECT
    strftime('%Y-%m', Order_Date) AS month,
    SUM(Net_Amount_INR) AS monthly_revenue
FROM sales_view
GROUP BY month
ORDER BY month;
"""

# 2. Revenue by Product Category
category_query = """
SELECT
    Category,
    SUM(Net_Amount_INR) AS total_revenue
FROM sales_view
GROUP BY Category
ORDER BY total_revenue DESC;
"""

# 3. Revenue by Customer Segment
segment_query = """
SELECT
    Customer_Segment,
    SUM(Net_Amount_INR) AS total_revenue
FROM sales_view
GROUP BY Customer_Segment
ORDER BY total_revenue DESC;
"""

# 4. Order Count by Order Status
status_query = """
SELECT
    Order_Status,
    COUNT(DISTINCT Order_ID) AS total_orders
FROM sales_view
GROUP BY Order_Status
ORDER BY total_orders DESC;
"""

# Execute queries
queries = {
    "monthly_revenue": monthly_query,
    "category_revenue": category_query,
    "segment_revenue": segment_query,
    "order_status": status_query
}

# Export results
for filename, query in queries.items():
    df = pd.read_sql_query(query, connection)

    output_path = output_folder / f"{filename}.csv"
    df.to_csv(output_path, index=False)

    print(f"\n{filename}")
    print(df.to_string(index=False))
    print(f"Saved: {output_path}")

connection.close()

print("\nAll dashboard chart datasets generated successfully!")
