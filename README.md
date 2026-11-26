Developed by: Debidutta Behera

Contact                     Details

Name                        Debidutta Behera
Mobile                      +917735256195
Email                       debiduttabehera5@gmail.com
Portfolio                   https://portfolio-debidutta.vercel.app/

Visit This Project          https://salesanalyticboard.streamlit.app/

Sales Analytics Dashboard

An interactive sales analytics dashboard built with Python, SQLite, Streamlit, Pandas, and Plotly. The project imports customer and order data from Excel files, stores the data in a relational SQLite database, joins the tables using Customer_ID, and presents key sales metrics and charts in a web dashboard.
1. Project objectives
- Import customer and order records from Excel into SQLite.
- Maintain the one-to-many relationship between customers and orders.
- Join both tables using Customer_ID.
- Display sales KPIs and interactive charts on one dashboard page.
- Allow users to filter the dashboard by date, category, customer segment, city, and order status.
2. Technology stack
Technology	Purpose
Python 3.10+	Application and data-processing language
SQLite	Relational database (included with Python)
Pandas	Excel/CSV loading and data analysis
OpenPyXL	Reading .xlsx Excel workbooks
Streamlit	Interactive web dashboard
Plotly	Interactive charts and visualizations


3. Project structure
The project is organized as follows:
Python Full Stack Developer/
│
├── database/
│   ├── sales.db                 # SQLite database (created by the setup scripts)
│   ├── schema.sql               # Database table definitions
│   └── queries.sql              # SQL queries and joined sales view
│
├── scripts/
│   ├── inspect_data.py          # Inspect source Excel files
│   ├── create_database.py       # Create the SQLite database/schema
│   ├── load_data.py             # Load Excel data into SQLite
│   ├── test_join.py             # Test the customer/order join
│   ├── analyze_sales.py         # Calculate sales KPIs
│   └── analyze_charts.py        # Export chart-summary CSV files
│
├── outputs/
│   ├── monthly_revenue.csv
│   ├── category_revenue.csv
│   ├── segment_revenue.csv
│   └── order_status.csv
│
├── app.py                       # Streamlit dashboard application
├── requirements.txt             # Python package dependencies
└── README.md                    # Project documentation
The Excel source files should be placed in the location expected by scripts/load_data.py. If the script expects different filenames, either rename the files or update the file paths in that script. The supplied customer workbook may be named customers (1).xlsx; use the exact filename configured in the loader.
4. Database design
The project uses two related tables:
- customers: one record per customer. Customer_ID is the primary key.
- orders: one record per order. Order_ID is the primary key and Customer_ID is a foreign key referencing customers.Customer_ID.
Relationship: one customer can have many orders.

The dashboard reads the combined dataset from the sales_view SQLite view. The view should join the tables using:
SELECT
    o.*,
    c.Customer_Name,
    c.Email,
    c.City,
    c.State,
    c.Customer_Segment,
    c.Acquisition_Channel
FROM orders AS o
JOIN customers AS c
    ON o.Customer_ID = c.Customer_ID;
Keep the actual view definition in database/queries.sql and make sure its output contains the fields referenced by app.py.
5. Business rules and KPI definitions
The dashboard follows the assignment's metric definitions:
- Total Net Revenue: sum of Net_Amount_INR.
- Total Orders: count of distinct Order_ID values.
- Unique Customers: count of distinct Customer_ID values in the filtered data.
- Average Order Value (AOV): total net revenue divided by the number of distinct non-cancelled orders.
- Monthly Revenue: sum of Net_Amount_INR, grouped by order month.
- Revenue by Category: sum of Net_Amount_INR, grouped by product category.
- Revenue by Segment/City: sum of Net_Amount_INR, grouped by customer segment or city.
- Orders by Status: count of distinct orders grouped by Order_Status.
Important assumptions:
1. Net_Amount_INR is the revenue field used for all revenue calculations.
2. Cancelled orders are expected to have a net amount of zero.
3. Returned orders remain in the dataset and are identified by Order_Status; they are not automatically removed from revenue calculations.
4. AOV excludes cancelled orders from its denominator.
5. Each order should appear only once in sales_view. A duplicate row caused by the join would inflate revenue and order metrics.
6. Setup and installation
Prerequisites
- Python 3.10 or newer
- pip (Python package installer)
- The project source files and the two Excel workbooks
Step 1: Open the project folder
Open PowerShell or Command Prompt and change to the project directory:
cd "C:\path\to\Python Full Stack Developer"
Replace the example path with the actual location of your project.
Step 2: Create and activate a virtual environment (recommended)
python -m venv venv
.\venv\Scripts\Activate.ps1
If PowerShell blocks script activation, you can use Command Prompt instead:
venv\Scripts\activate.bat
Step 3: Install required packages
python -m pip install --upgrade pip
pip install -r requirements.txt
7. Build the database and load data
Run the project scripts from the root project directory so relative paths resolve correctly. Use the following sequence, provided it matches the script responsibilities in your project:
python scripts/inspect_data.py
python scripts/create_database.py
python scripts/load_data.py
python scripts/test_join.py
Confirm that database/sales.db has been created and that the customer/order join returns the expected records. The database should contain the customers and orders tables and the sales_view view used by the dashboard.
8. Run the analysis scripts
python scripts/analyze_sales.py
python scripts/analyze_charts.py
The chart-analysis script is expected to write its summary CSV files to the outputs/ directory. These files are useful for checking the grouped results independently of the dashboard.
9. Start the dashboard
From the project root directory, run:
streamlit run app.py
Streamlit will print a local address (usually http://localhost:8501). Open that address in your browser. Stop the dashboard with Ctrl + C in the terminal.
10. Dashboard features
The dashboard is designed to provide:
- KPI cards for total net revenue, total orders, unique customers, and average order value.
- Monthly revenue trend.
- Revenue by product category.
- Revenue by customer segment.
- Order count by order status, including returned and cancelled orders.
- Sidebar filters for date range, category, customer segment, city, and order status.
- A transaction-level data table and CSV export, if enabled in the current app.py implementation.
All charts and KPI values should update when filters are changed.
11. Validation checklist
Before submitting the project, verify the following:
- [ ] Both Excel files load without errors.
- [ ] customers.Customer_ID is unique and is the primary key.
- [ ] orders.Order_ID is unique and orders.Customer_ID references a valid customer.
- [ ] The join uses Customer_ID and does not create duplicate order rows.
- [ ] The sales_view contains the columns required by app.py.
- [ ] Cancelled orders have zero Net_Amount_INR values, as specified by the assignment.
- [ ] Returned orders remain visible and identifiable by status.
- [ ] KPI calculations follow the definitions in Section 5.
- [ ] All dashboard filters work and update the KPIs/charts.
- [ ] The dashboard starts successfully using streamlit run app.py.
12. Common troubleshooting
ModuleNotFoundError

Activate the virtual environment and run pip install -r requirements.txt again. Confirm that the terminal is using the same Python environment in which the packages were installed.

Database or sales_view not found

Run the database creation and data-loading scripts from the project root. Check that database/sales.db exists and that sales_view has been created in that database.

Excel file not found

Check the workbook names and the paths configured in scripts/load_data.py. In particular, confirm whether the customer workbook is named customers.xlsx or customers (1).xlsx.

Dashboard reports missing columns

Compare the required column names in app.py with the columns selected by sales_view in database/queries.sql. Column names must match, including underscores and spelling.

Charts or revenue values look too high

Check that the join produces one row per Order_ID. A one-to-many customer-to-orders join should not duplicate an order when customers.Customer_ID is unique.
13. Assumptions and scope
- SQLite is used as the database, so a separate database server is not required.
- The dashboard is a local Streamlit application unless it is separately deployed to a hosting service.
- The source Excel workbooks are the input data; generated database and CSV files can be recreated by running the scripts.
- No authentication or role-based access control is included unless it has been implemented separately.
14. Submission contents
Submit the project source code, database/schema.sql, database/queries.sql, the data-loading script, app.py, requirements.txt, and this README. Include the dashboard deployment link only if the application has actually been deployed.
