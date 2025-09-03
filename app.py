import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="Sales Dashboard", page_icon="📊", layout="wide")

# Load data
@st.cache_data
def load_data():
    try:
        df = pd.read_csv("sales_data.csv")
    except FileNotFoundError:
        # Fallback sample data
        data = {
            "Month": ["Jan", "Jan", "Feb", "Feb", "Mar", "Mar"],
            "Zone": ["North", "South", "North", "South", "North", "South"],
            "Distributor": ["D1", "D2", "D1", "D3", "D2", "D3"],
            "Sales": [12000, 15000, 18000, 10000, 22000, 17000]
        }
        df = pd.DataFrame(data)
    return df

sales_df = load_data()

# Sidebar filters
st.sidebar.header("Filters")
month_filter = st.sidebar.multiselect("Select Month", options=sales_df["Month"].unique(), default=sales_df["Month"].unique())
zone_filter = st.sidebar.multiselect("Select Zone", options=sales_df["Zone"].unique(), default=sales_df["Zone"].unique())

filtered_df = sales_df.query("Month == @month_filter and Zone == @zone_filter")

# Main dashboard
st.title("📊 Sales Dashboard")

# KPIs
col1, col2, col3 = st.columns(3)
with col1:
    st.metric("Total Sales", f"${filtered_df['Sales'].sum():,.0f}")
with col2:
    st.metric("Avg Sales", f"${filtered_df['Sales'].mean():,.0f}")
with col3:
    st.metric("Top Sale", f"${filtered_df['Sales'].max():,.0f}")

st.markdown("---")

# Charts
col1, col2 = st.columns(2)
with col1:
    fig_sales = px.bar(filtered_df, x="Distributor", y="Sales", color="Zone", barmode="group", title="Sales by Distributor")
    st.plotly_chart(fig_sales, use_container_width=True)
with col2:
    fig_zone = px.pie(filtered_df, values="Sales", names="Zone", title="Sales by Zone")
    st.plotly_chart(fig_zone, use_container_width=True)

fig_trend = px.line(filtered_df, x="Month", y="Sales", color="Zone", markers=True, title="Monthly Sales Trend")
st.plotly_chart(fig_trend, use_container_width=True)
