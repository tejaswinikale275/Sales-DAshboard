# Sales & Revenue Analysis Dashboard
# Run in VS Code
# Install required libraries first:
# pip install streamlit pandas plotly openpyxl

import streamlit as st
import pandas as pd
import plotly.express as px

# Page title
st.set_page_config(page_title="Sales Dashboard", layout="wide")

st.title("📊 Sales & Revenue Analysis Dashboard")

# Upload CSV or Excel File
uploaded_file = st.file_uploader(
    "Upload CSV or Excel File",
    type=["csv", "xlsx"]
)

if uploaded_file is not None:

    # Read file
    if uploaded_file.name.endswith(".csv"):
        df = pd.read_csv(uploaded_file)
    else:
        df = pd.read_excel(uploaded_file)

    st.subheader("Dataset Preview")
    st.dataframe(df)

    # Convert Order Date to datetime
    if "Order Date" in df.columns:
        df["Order Date"] = pd.to_datetime(df["Order Date"])

    # Sidebar Filters
    st.sidebar.header("Filters")

    # Category Filter
    if "Category" in df.columns:
        category = st.sidebar.multiselect(
            "Select Category",
            options=df["Category"].unique(),
            default=df["Category"].unique()
        )

        df = df[df["Category"].isin(category)]

    # Region Filter
    if "Region" in df.columns:
        region = st.sidebar.multiselect(
            "Select Region",
            options=df["Region"].unique(),
            default=df["Region"].unique()
        )

        df = df[df["Region"].isin(region)]

    # KPI Calculations
    total_sales = df["Sales"].sum()
    total_profit = df["Profit"].sum()
    total_orders = df.shape[0]

    # KPI Display
    st.subheader("📌 Key Performance Indicators")

    col1, col2, col3 = st.columns(3)

    col1.metric("Total Sales", f"₹ {total_sales:,.2f}")
    col2.metric("Total Profit", f"₹ {total_profit:,.2f}")
    col3.metric("Total Orders", total_orders)

    # Revenue Trend Chart
    st.subheader("📈 Revenue Trend")

    if "Order Date" in df.columns:
        sales_trend = df.groupby("Order Date")["Sales"].sum().reset_index()

        fig1 = px.line(
            sales_trend,
            x="Order Date",
            y="Sales",
            title="Sales Over Time"
        )

        st.plotly_chart(fig1, use_container_width=True)

    # Top Products
    st.subheader("🏆 Top Performing Products")

    if "Product Name" in df.columns:
        top_products = (
            df.groupby("Product Name")["Sales"]
            .sum()
            .sort_values(ascending=False)
            .head(10)
            .reset_index()
        )

        fig2 = px.bar(
            top_products,
            x="Sales",
            y="Product Name",
            orientation="h",
            title="Top 10 Products"
        )

        st.plotly_chart(fig2, use_container_width=True)

    # Sales by Category
    st.subheader("📊 Sales by Category")

    if "Category" in df.columns:
        category_sales = (
            df.groupby("Category")["Sales"]
            .sum()
            .reset_index()
        )

        fig3 = px.pie(
            category_sales,
            names="Category",
            values="Sales",
            title="Category Wise Sales"
        )

        st.plotly_chart(fig3, use_container_width=True)

    # Download Filtered Data
    st.subheader("⬇️ Download Filtered Data")

    csv = df.to_csv(index=False).encode("utf-8")

    st.download_button(
        label="Download CSV",
        data=csv,
        file_name="filtered_sales_data.csv",
        mime="text/csv"
    )

else:
    st.info("Please upload a CSV or Excel file")python -m streamlit run app.pypython -m streamlit run app.py