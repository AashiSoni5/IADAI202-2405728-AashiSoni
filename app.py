# ================================================
# 🚚 Last-mile Delivery Performance Dashboard
# Mathematics for AI-II | Formative Assessment 2
# Created by: [Your Name]
# ================================================

import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px

st.set_page_config(page_title="Delivery Performance Dashboard", layout="wide")

@st.cache_data
def load_data():
    df = pd.read_csv("delivery_data.csv")
    df = df.dropna(subset=["Delivery_Time"])
    for col in ["Weather", "Traffic", "Vehicle", "Area", "Category"]:
        df[col].fillna("Unknown", inplace=True)

    threshold = df["Delivery_Time"].mean() + df["Delivery_Time"].std()
    df["Late_Delivery"] = np.where(df["Delivery_Time"] > threshold, 1, 0)
    df["Age_Group"] = pd.cut(df["Agent_Age"], bins=[0, 25, 40, 100],
                             labels=["<25", "25–40", "40+"], include_lowest=True)

    if "Date" in df.columns:
        df["Month"] = pd.to_datetime(df["Date"]).dt.strftime("%b")
    else:
        df["Month"] = np.random.choice(["Jan","Feb","Mar","Apr","May","Jun"], size=len(df))

    return df

df = load_data()

st.sidebar.header("🔍 Filter Options")
weather = st.sidebar.multiselect("Weather", df["Weather"].unique(), default=df["Weather"].unique())
traffic = st.sidebar.multiselect("Traffic", df["Traffic"].unique(), default=df["Traffic"].unique())
vehicle = st.sidebar.multiselect("Vehicle Type", df["Vehicle"].unique(), default=df["Vehicle"].unique())
category = st.sidebar.multiselect("Product Category", df["Category"].unique(), default=df["Category"].unique())
area = st.sidebar.multiselect("Area", df["Area"].unique(), default=df["Area"].unique())

filtered_df = df[
    df["Weather"].isin(weather)
    & df["Traffic"].isin(traffic)
    & df["Vehicle"].isin(vehicle)
    & df["Category"].isin(category)
    & df["Area"].isin(area)
]

avg_time = filtered_df["Delivery_Time"].mean()
late_percent = filtered_df["Late_Delivery"].mean() * 100
total_deliveries = len(filtered_df)

st.title("🚛 Last-mile Delivery Performance Dashboard")
st.markdown("### Interactive insights for logistics performance optimization")

col1, col2, col3 = st.columns(3)
col1.metric("Average Delivery Time", f"{avg_time:.2f} mins")
col2.metric("% Late Deliveries", f"{late_percent:.1f}%")
col3.metric("Total Deliveries", f"{total_deliveries}")

st.markdown("---")

tab1, tab2, tab3 = st.tabs(["📊 Core Visuals", "📈 Optional Insights", "ℹ️ About"])

with tab1:
    st.subheader("1️⃣ Delay Analyzer: Weather vs Traffic")
    delay_chart = filtered_df.groupby(["Weather", "Traffic"])["Delivery_Time"].mean().reset_index()
    fig_delay = px.bar(delay_chart, x="Weather", y="Delivery_Time", color="Traffic",
                       labels={"Delivery_Time": "Avg Delivery Time (mins)"})
    st.plotly_chart(fig_delay, use_container_width=True)

    st.subheader("2️⃣ Vehicle Comparison")
    vehicle_chart = filtered_df.groupby("Vehicle")["Delivery_Time"].mean().reset_index()
    fig_vehicle = px.bar(vehicle_chart, x="Vehicle", y="Delivery_Time", color="Vehicle",
                         labels={"Delivery_Time": "Avg Delivery Time (mins)"})
    st.plotly_chart(fig_vehicle, use_container_width=True)

    st.subheader("3️⃣ Agent Performance")
    fig_agent = px.scatter(filtered_df, x="Agent_Rating", y="Delivery_Time", color="Age_Group",
                           labels={"Agent_Rating": "Agent Rating", "Delivery_Time": "Delivery Time (mins)"},
                           title="Agent Rating vs Delivery Time")
    st.plotly_chart(fig_agent, use_container_width=True)

    st.subheader("4️⃣ Area Heatmap")
    area_chart = filtered_df.groupby("Area")["Delivery_Time"].mean().reset_index()
    fig_heat = px.density_heatmap(area_chart, x="Area", y="Delivery_Time",
                                  color_continuous_scale="RdYlGn_r",
                                  title="Average Delivery Time by Area")
    st.plotly_chart(fig_heat, use_container_width=True)

    st.subheader("5️⃣ Category Visualizer")
    fig_category = px.box(filtered_df, x="Category", y="Delivery_Time", color="Category",
                          title="Delivery Time Distribution by Category")
    st.plotly_chart(fig_category, use_container_width=True)

with tab2:
    st.subheader("📅 Monthly Delivery Trend")
    monthly = filtered_df.groupby("Month")["Delivery_Time"].mean().reset_index()
    fig_month = px.line(monthly, x="Month", y="Delivery_Time", markers=True,
                        title="Average Delivery Time by Month",
                        labels={"Delivery_Time": "Avg Delivery Time (mins)"})
    st.plotly_chart(fig_month, use_container_width=True)

    st.subheader("⏱️ Delivery Time Distribution")
    fig_hist = px.histogram(filtered_df, x="Delivery_Time", nbins=20, color="Traffic",
                            title="Delivery Time Distribution (by Traffic Condition)")
    st.plotly_chart(fig_hist, use_container_width=True)

with tab3:
    st.markdown("""
    ### ℹ️ About This Dashboard
    - **Course:** Mathematics for AI-II  
    - **Assessment:** FA-2 (Dashboarding & Deployment)  
    - **Objective:** Transform FA-1 storyboard into a functional dashboard  
    - **Tools Used:** Python, Pandas, Plotly, Streamlit  
    - **Author:** [Your Name] – *LogiSight Analytics Pvt. Ltd.*  
    """)

st.markdown("---")
st.markdown("© 2025 LogiSight Analytics Pvt. Ltd. | Streamlit Dashboard")
