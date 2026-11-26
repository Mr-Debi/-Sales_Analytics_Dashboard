
-- Create a view combining customers and orders

CREATE VIEW IF NOT EXISTS sales_view AS

SELECT
    o.Order_ID,
    o.Customer_ID,
    c.Customer_Name,
    c.Email,
    c.City,
    c.State,
    c.Customer_Segment,
    c.Acquisition_Channel,

    o.Order_Date,
    o.Product_ID,
    o.Product_Name,
    o.Category,
    o.Quantity,
    o.Unit_Price_INR,
    o.Discount_Rate,
    o.Net_Amount_INR,
    o.Payment_Method,
    o.Order_Status

FROM orders AS o

INNER JOIN customers AS c
ON o.Customer_ID = c.Customer_ID;
