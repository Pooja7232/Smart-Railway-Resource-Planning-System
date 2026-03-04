# app.py
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from utils.preprocessing import preprocess_data
from utils.forecasting import train_model, predict_demand
from utils.recommendations import recommend_resources

# -----------------------------
# 1️⃣ Page Config
# -----------------------------
st.set_page_config(
    page_title="Smart Railway Resource Planning",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.title("🚆 Smart Railway Resource Planning System")

# -----------------------------
# 2️⃣ Load Dataset Directly
# -----------------------------
DATA_PATH = "data/railway_dataset.csv"  # make sure this CSV is in the same folder

@st.cache_data
def load_data(path):
    df = pd.read_csv(path)
    df = preprocess_data(df)
    return df

df = load_data(DATA_PATH)

# -----------------------------
# 3️⃣ Dataset Overview
# -----------------------------
st.subheader("📊 Dataset Preview")
st.dataframe(df.head())

st.subheader("🧮 Summary Statistics")
st.write(df.describe())

# -----------------------------
# 4️⃣ Passenger Demand Visualization
# -----------------------------
st.subheader("Passenger Demand by Route")
route_demand = df.groupby('Route')['Passenger_Count'].sum().sort_values(ascending=False)
st.bar_chart(route_demand)

st.subheader("Passenger Demand Over Time")
if 'Date' in df.columns:
    df['Date'] = pd.to_datetime(df['Date'])
    daily_demand = df.groupby('Date')['Passenger_Count'].sum()
    st.line_chart(daily_demand)

# -----------------------------
# 5️⃣ Train Prediction Model
# -----------------------------
st.subheader("Predict Passenger Demand")
model = train_model(df)

col1, col2, col3, col4 = st.columns(4)
with col1:
    day = st.slider("Day", 1, 31, 15)
with col2:
    month = st.slider("Month", 1, 12, 6)
with col3:
    holiday = st.selectbox("Holiday?", [0, 1])
with col4:
    current_coaches = st.number_input("Current Coaches", min_value=1, value=10)

if st.button("Predict Demand"):
    predicted = predict_demand(model, day, month, holiday)
    st.success(f"Predicted Passenger Count: {predicted}")

    # -----------------------------
    # 6️⃣ Resource Recommendation
    # -----------------------------
    recommendation = recommend_resources(predicted, current_coaches)
    st.info(f"Recommendation: {recommendation}")

# -----------------------------
# 7️⃣ Platform Usage Insights (Optional)
# -----------------------------
if 'Platform_Number' in df.columns:
    st.subheader("Platform Usage")
    platform_usage = df.groupby('Platform_Number')['Passenger_Count'].sum()
    st.bar_chart(platform_usage)

# -----------------------------
# 8️⃣ Additional Insights
# -----------------------------
st.subheader("High-Demand Routes")
high_demand_routes = route_demand[route_demand > route_demand.mean()]
st.write(high_demand_routes)

st.subheader("Suggested Resource Allocation")
allocation_df = df.groupby('Route').agg(
    Total_Passengers=('Passenger_Count', 'sum'),
    Current_Coaches=('Number_of_Coaches', 'mean')
).reset_index()
allocation_df['Recommended_Coaches'] = allocation_df['Total_Passengers'] // 100 + 1  # simple logic
st.dataframe(allocation_df)

st.caption("✅ This system helps reduce overcrowding, improve passenger experience, and optimize resource allocation.")