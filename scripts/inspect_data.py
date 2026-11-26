
import pandas as pd
from pathlib import Path

# Find the main project folder
project_folder = Path(__file__).resolve().parent.parent

# Excel file locations
customers_file = project_folder / "data" / "customers (1).xlsx"
orders_file = project_folder / "data" / "orders.xlsx"

# Read Excel files
customers = pd.read_excel(customers_file)
orders = pd.read_excel(orders_file)

# Display customer information
print("\n========== CUSTOMERS DATA ==========")
print(customers.head())

print("\nTotal customers:", len(customers))
print("Customer columns:", list(customers.columns))

# Display order information
print("\n========== ORDERS DATA ==========")
print(orders.head())

print("\nTotal orders:", len(orders))
print("Order columns:", list(orders.columns))

# Check missing values
print("\n========== MISSING VALUES ==========")
print("Customers:")
print(customers.isnull().sum())

print("\nOrders:")
print(orders.isnull().sum())

print("\nExcel files read successfully!")
