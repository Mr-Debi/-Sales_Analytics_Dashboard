
import sqlite3
from pathlib import Path

# Find the project folder
project_folder = Path(__file__).resolve().parent.parent

# Database file location
database_folder = project_folder / "database"
database_folder.mkdir(exist_ok=True)

database_path = database_folder / "sales.db"

# SQL schema file location
schema_path = database_folder / "schema.sql"

# Connect to SQLite database
connection = sqlite3.connect(database_path)

# Enable foreign key checking
connection.execute("PRAGMA foreign_keys = ON")

# Read SQL commands
with open(schema_path, "r", encoding="utf-8") as file:
    schema = file.read()

# Create tables
connection.executescript(schema)

# Save and close
connection.commit()
connection.close()

print("Database created successfully!")
print("Database location:", database_path)
print("Customers and orders tables created!")
