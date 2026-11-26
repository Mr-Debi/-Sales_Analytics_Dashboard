
import sqlite3
from pathlib import Path

import pandas as pd
import plotly.express as px
import streamlit as st

# ==========================================
# 1. PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="Sales Analytics Dashboard",
    page_icon="📊",
    layout="wide"
)

# ==========================================
# 2. DATABASE CONNECTION
# ==========================================

PROJECT_FOLDER = Path(__file__).resolve().parent
DATABASE_PATH = PROJECT_FOLDER / "database" / "sales.db"


@st.cache_data
def load_sales_data():
    if not DATABASE_PATH.exists():
        raise FileNotFoundError(
            f"Database not found: {DATABASE_PATH}"
        )

    connection = sqlite3.connect(DATABASE_PATH)

    try:
        df = pd.read_sql_query(
            "SELECT * FROM sales_view",
            connection
        )
    finally:
        connection.close()

    if df.empty:
        raise ValueError("No sales records found in sales_view.")

    required_columns = [
        "Order_ID",
        "Customer_ID",
        "Order_Date",
        "Category",
        "Product_Name",
        "Net_Amount_INR",
        "Order_Status",
        "Customer_Segment",
        "City"
    ]

    missing = [
        col for col in required_columns
        if col not in df.columns
    ]

    if missing:
        raise ValueError(
            f"Missing columns in sales_view: {missing}"
        )

    df["Order_Date"] = pd.to_datetime(
        df["Order_Date"],
        errors="coerce"
    )

    df["Net_Amount_INR"] = pd.to_numeric(
        df["Net_Amount_INR"],
        errors="coerce"
    ).fillna(0)

    df = df.dropna(subset=["Order_Date"])

    return df


# ==========================================
# 3. LOAD DATA
# ==========================================

st.title("📊 Sales Analytics Dashboard")

st.caption(
    "Interactive sales performance analysis | "
    "Python • SQLite • Pandas • Plotly"
)

try:
    sales_df = load_sales_data()

except Exception as error:
    st.error(f"Unable to load sales data: {error}")
    st.stop()


# ==========================================
# 4. SIDEBAR FILTERS
# ==========================================

st.sidebar.title("🔎 Dashboard Filters")

min_date = sales_df["Order_Date"].min().date()
max_date = sales_df["Order_Date"].max().date()

selected_dates = st.sidebar.date_input(
    "Select Date Range",
    value=(min_date, max_date),
    min_value=min_date,
    max_value=max_date
)

if len(selected_dates) == 2:
    start_date, end_date = selected_dates

    if start_date > end_date:
        st.sidebar.error("Invalid date range.")
        st.stop()
else:
    start_date, end_date = min_date, max_date

selected_categories = st.sidebar.multiselect(
    "Product Category",
    options=sorted(
        sales_df["Category"].dropna().unique()
    )
)

selected_segments = st.sidebar.multiselect(
    "Customer Segment",
    options=sorted(
        sales_df["Customer_Segment"].dropna().unique()
    )
)

selected_cities = st.sidebar.multiselect(
    "City",
    options=sorted(
        sales_df["City"].dropna().unique()
    )
)

selected_status = st.sidebar.multiselect(
    "Order Status",
    options=sorted(
        sales_df["Order_Status"].dropna().unique()
    )
)

# ==========================================
# 5. APPLY FILTERS
# ==========================================

filtered_df = sales_df.copy()

filtered_df = filtered_df[
    (filtered_df["Order_Date"].dt.date >= start_date)
    & (filtered_df["Order_Date"].dt.date <= end_date)
]

if selected_categories:
    filtered_df = filtered_df[
        filtered_df["Category"].isin(selected_categories)
    ]

if selected_segments:
    filtered_df = filtered_df[
        filtered_df["Customer_Segment"].isin(selected_segments)
    ]

if selected_cities:
    filtered_df = filtered_df[
        filtered_df["City"].isin(selected_cities)
    ]

if selected_status:
    filtered_df = filtered_df[
        filtered_df["Order_Status"].isin(selected_status)
    ]

# ==========================================
# 6. CALCULATE KPI METRICS
# ==========================================

total_revenue = filtered_df["Net_Amount_INR"].sum()

total_orders = filtered_df["Order_ID"].nunique()

unique_customers = filtered_df["Customer_ID"].nunique()

non_cancelled_orders = filtered_df.loc[
    filtered_df["Order_Status"] != "Cancelled",
    "Order_ID"
].nunique()

average_order_value = (
    total_revenue / non_cancelled_orders
    if non_cancelled_orders > 0
    else 0
)

# ==========================================
# 7. DISPLAY KPI CARDS
# ==========================================

st.subheader("Business Overview")

col1, col3, col2, col4 = st.columns(4)

col1.metric(
    "Total Net Revenue",
    f"₹{total_revenue:,.0f}"
)

col2.metric(
    "Total Orders",
    f"{total_orders:,}"
)

col3.metric(
    "Unique Customers",
    f"{unique_customers:,}"
)

col4.metric(
    "Average Order Value",
    f"₹{average_order_value:,.2f}"
)

st.divider()

if filtered_df.empty:
    st.warning("No records match your selected filters.")
    st.stop()

# ==========================================
# 8. MONTHLY REVENUE TREND
# ==========================================

st.subheader("📈 Monthly Revenue Trend")

monthly_df = (
    filtered_df.assign(
        Month=filtered_df["Order_Date"].dt.to_period("M").astype(str)
    )
    .groupby("Month", as_index=False)["Net_Amount_INR"]
    .sum()
)

monthly_chart = px.line(
    monthly_df,
    x="Month",
    y="Net_Amount_INR",
    markers=True,
    title="Monthly Net Revenue",
    labels={
        "Month": "Month",
        "Net_Amount_INR": "Revenue (INR)"
    },
    template="plotly_white"
)

monthly_chart.update_traces(
    line=dict(width=3)
)

st.plotly_chart(
    monthly_chart,
    use_container_width=True
)

# ==========================================
# 9. CATEGORY AND SEGMENT ANALYSIS
# ==========================================

col1, col2 = st.columns(2)

with col1:
    st.subheader("📦 Revenue by Category")

    category_df = (
        filtered_df.groupby("Category", as_index=False)
        ["Net_Amount_INR"].sum()
        .sort_values("Net_Amount_INR", ascending=False)
    )

    category_chart = px.bar(
        category_df,
        x="Category",
        y="Net_Amount_INR",
        color="Category",
        title="Category-wise Revenue",
        template="plotly_white"
    )

    st.plotly_chart(
        category_chart,
        use_container_width=True
    )

with col2:
    st.subheader("👥 Revenue by Customer Segment")

    segment_df = (
        filtered_df.groupby(
            "Customer_Segment",
            as_index=False
        )["Net_Amount_INR"].sum()
    )

    segment_chart = px.pie(
        segment_df,
        names="Customer_Segment",
        values="Net_Amount_INR",
        hole=0.45,
        title="Revenue Distribution by Segment"
    )

    st.plotly_chart(
        segment_chart,
        use_container_width=True
    )

# ==========================================
# 10. ORDER STATUS ANALYSIS
# ==========================================

st.subheader("📋 Orders by Status")

status_df = (
    filtered_df.groupby("Order_Status", as_index=False)
    ["Order_ID"].nunique()
    .rename(columns={"Order_ID": "Total Orders"})
)

status_chart = px.bar(
    status_df,
    x="Order_Status",
    y="Total Orders",
    color="Order_Status",
    title="Order Status Distribution",
    template="plotly_white"
)

st.plotly_chart(
    status_chart,
    use_container_width=True
)

# ==========================================
# 11. SALES DATA TABLE
# ==========================================

st.subheader("📄 Sales Transaction Details")

display_columns = [
    "Order_ID",
    "Customer_Name",
    "City",
    "Product_Name",
    "Category",
    "Quantity",
    "Net_Amount_INR",
    "Payment_Method",
    "Order_Status"
]

available_columns = [
    col for col in display_columns
    if col in filtered_df.columns
]

st.dataframe(
    filtered_df[available_columns],
    use_container_width=True,
    hide_index=True
)

# ==========================================
# 12. DOWNLOAD FILTERED DATA
# ==========================================

csv_data = filtered_df.to_csv(
    index=False
).encode("utf-8")

st.download_button(
    label="⬇️ Download Filtered Sales Data",
    data=csv_data,
    file_name="filtered_sales_data.csv",
    mime="text/csv"
)

# ==========================================
# 13. FOOTER
# ==========================================

st.divider()

st.caption(
    "Sales Analytics Dashboard | "
    "Built with Python, Streamlit, SQLite and Plotly"
)

