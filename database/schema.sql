
-- Enable customer-to-orders relationship
PRAGMA foreign_keys = ON;

-- Create customers table
CREATE TABLE IF NOT EXISTS customers (
    Customer_ID TEXT PRIMARY KEY,
    Customer_Name TEXT,
    Email TEXT,
    City TEXT,
    State TEXT,
    Customer_Segment TEXT,
    Join_Date TEXT,
    Acquisition_Channel TEXT
);

-- Create orders table
CREATE TABLE IF NOT EXISTS orders (
    Order_ID TEXT PRIMARY KEY,
    Customer_ID TEXT NOT NULL,
    Order_Date TEXT,
    Product_ID TEXT,
    Product_Name TEXT,
    Category TEXT,
    Quantity INTEGER,
    Unit_Price_INR REAL,
    Discount_Rate REAL,
    Net_Amount_INR REAL,
    Payment_Method TEXT,
    Order_Status TEXT,

    FOREIGN KEY (Customer_ID)
    REFERENCES customers(Customer_ID)
);

-- Create an index for faster customer-based joins
CREATE INDEX IF NOT EXISTS idx_orders_customer_id
ON orders(Customer_ID);
