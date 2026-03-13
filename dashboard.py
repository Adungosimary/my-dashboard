import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px

st.set_page_config(page_title="My Dashboard", layout="wide")

st.title("📊 My Data Dashboard")
st.markdown("---")

# Sidebar
st.sidebar.header("⚙️ Controls")
num_days = st.sidebar.slider("Number of days", 30, 365, 90)
region = st.sidebar.multiselect(
    "Select Regions",
    ["North", "South", "East", "West"],
    default=["North", "South"]
)

# Generate data
df = pd.DataFrame({
    "Date": pd.date_range("2024-01-01", periods=num_days, freq="D"),
    "Sales": np.random.randint(100, 1000, num_days).cumsum(),
    "Profit": np.random.randint(50, 300, num_days).cumsum(),
    "Region": np.random.choice(["North", "South", "East", "West"], num_days),
})

# Filter by region
df = df[df["Region"].isin(region)] if region else df

# KPI cards
st.subheader("Key Metrics")
col1, col2, col3 = st.columns(3)
col1.metric("💰 Total Sales", f"${df.Sales.sum():,}")
col2.metric("📈 Total Profit", f"${df.Profit.sum():,}")
col3.metric("📅 Days Shown", num_days)

st.markdown("---")

# Line chart
st.subheader("Sales Over Time")
fig1 = px.line(df, x="Date", y="Sales", color="Region")
st.plotly_chart(fig1, use_container_width=True)

# Two columns
left, right = st.columns(2)

with left:
    st.subheader("Profit Over Time")
    fig2 = px.bar(df, x="Date", y="Profit", color="Region")
    st.plotly_chart(fig2, use_container_width=True)

with right:
    st.subheader("Sales by Region")
    region_df = df.groupby("Region")["Sales"].sum().reset_index()
    fig3 = px.pie(region_df, names="Region", values="Sales", hole=0.4)
    st.plotly_chart(fig3, use_container_width=True)

st.markdown("---")
st.caption("Data is randomly generated for demo purposes")
