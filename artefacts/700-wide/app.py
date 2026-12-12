import pandas as pd
import plotly.express as px
import streamlit as st

# --- 1. Page Configuration ---
st.set_page_config(
    page_title="Sales Performance Dashboard", page_icon="📊", layout="wide"
)

# --- 2. Load Data from Local Parquet Files ---
@st.cache_data
def load_data():
    daily_sales = pd.read_parquet("gold/daily_sales_by_category.parquet")
    returns_rate = pd.read_parquet("gold/returns_rate.parquet")
    
    # Ensure date columns are datetime/date type
    daily_sales["order_date"] = pd.to_datetime(daily_sales["order_date"]).dt.date
    returns_rate["order_date"] = pd.to_datetime(returns_rate["order_date"]).dt.date
    
    return daily_sales, returns_rate

try:
    df_sales, df_returns = load_data()
except Exception as e:
    st.error(f"Error loading parquet files: {e}")
    st.stop()

# --- 3. Sidebar Date-Range Filter ---
st.sidebar.header("Filter Options")

min_date = min(df_sales["order_date"].min(), df_returns["order_date"].min())
max_date = max(df_sales["order_date"].max(), df_returns["order_date"].max())

# Default range: last 30 days (or max range if less than 30 days available)
default_start = max(min_date, max_date - pd.Timedelta(days=30))
default_end = max_date

date_range = st.sidebar.date_input(
    "Select Date Range",
    value=(default_start, default_end),
    min_value=min_date,
    max_value=max_date
)

# Handle date input tuple vs single date edge case
if isinstance(date_range, tuple) and len(date_range) == 2:
    start_date, end_date = date_range
else:
    start_date, end_date = min_date, max_date

# Filter dataframes based on selected date range
mask_sales = (df_sales["order_date"] >= start_date) & (df_sales["order_date"] <= end_date)
mask_returns = (df_returns["order_date"] >= start_date) & (df_returns["order_date"] <= end_date)

filtered_sales = df_sales[mask_sales]
filtered_returns = df_returns[mask_returns]

# --- 4. Main Dashboard Header ---
st.title("📊 Sales Performance Dashboard")
st.markdown(f"Showing data from **{start_date}** to **{end_date}**")

# --- 5. Two Metric Cards ---
col1, col2 = st.columns(2)

total_revenue_val = filtered_sales["total_revenue"].sum()
avg_returns_rate_val = filtered_returns["returns_rate_pct"].mean()

with col1:
    st.metric(label="Total Revenue", value=f"${total_revenue_val:,.2f}")

with col2:
    st.metric(label="Average Returns Rate", value=f"{avg_returns_rate_val:.2f}%" if not pd.isna(avg_returns_rate_val) else "N/A")

st.markdown("---")

# --- 6. Chart 1: Grouped Bar — Total Revenue by Region (colored by product_category) ---
st.subheader("Total Revenue by Region and Product Category")
if not filtered_sales.empty:
    fig_revenue = px.bar(
        filtered_sales,
        x="region",
        y="total_revenue",
        color="product_category",
        barmode="group",
        labels={"region": "Region", "total_revenue": "Total Revenue ($)", "product_category": "Product Category"},
        template="plotly_white"
    )
    st.plotly_chart(fig_revenue, use_container_width=True)
else:
    st.info("No sales data available for the selected date range.")

# --- 7. Chart 2: Line — Returns Rate % Over Time ---
st.subheader("Returns Rate Over Time")
if not filtered_returns.empty:
    fig_returns = px.line(
        filtered_returns.sort_values("order_date"),
        x="order_date",
        y="returns_rate_pct",
        markers=True,
        labels={"order_date": "Order Date", "returns_rate_pct": "Returns Rate (%)"},
        template="plotly_white"
    )
    st.plotly_chart(fig_returns, use_container_width=True)
else:
    st.info("No returns data available for the selected date range.")

# --- 8. Footer: Data Last Updated ---
st.markdown("---")
latest_date = max_date if not df_sales.empty else "Unknown"
st.markdown(f"*Data last updated: {latest_date}*")
