
import sqlite3
import pandas as pd
from pathlib import Path

# Find project folder
project_folder = Path(__file__).resolve().parent.parent

# Database and SQL file paths
database_path = project_folder / "database" / "sales.db"
sql_path = project_folder / "database" / "queries.sql"

# Connect to database
connection = sqlite3.connect(database_path)

# Execute SQL file to create the view
with open(sql_path, "r", encoding="utf-8") as file:
    sql_query = file.read()

connection.executescript(sql_query)

# Read joined data
sales_data = pd.read_sql_query(
    "SELECT * FROM sales_view",
    connection
)
# Find completed orders:
    # "SELECT * FROM sales_view WHERE Order_Status = 'Completed';",connection
# Find total revenue:
    # "SELECT SUM(Net_Amount_INR) FROM sales_view;",connection
# Find revenue by category:
    # "SELECT Category, SUM(Net_Amount_INR) AS Total_Revenue FROM sales_view GROUP BY Category;",connection

# Display results
print("\n========== JOINED SALES DATA ==========")
print(sales_data.head(10))

print("\nTotal joined records:", len(sales_data))

print("\n========== CUSTOMER DETAILS ==========")
print(sales_data[
    ["Customer_ID", "Customer_Name", "City"]
].head())

print("\n========== ORDER DETAILS ==========")
print(sales_data[
    ["Order_ID", "Product_Name", "Net_Amount_INR"]
].head())

connection.close()

print("\nSQL JOIN completed successfully!")

