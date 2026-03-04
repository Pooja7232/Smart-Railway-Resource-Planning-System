import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

from utils.preprocessing import preprocess_data
from utils.forecasting import train_model, predict_demand
from utils.recommendations import recommend_resources

st.set_page_config(page_title="Smart Railway Resource Planning")

st.title("🚆 Smart Railway Resource Planning System")

# Upload dataset
uploaded_file = st.file_uploader("Upload Railway Dataset (CSV)", type="csv")

if uploaded_file:
    df = pd.read_csv(uploaded_file)
    df = preprocess_data(df)
    
    st.subheader("Dataset Preview")
    st.write(df.head())
    
    # Demand Visualization
    st.subheader("Passenger Demand by Route")
    route_demand = df.groupby('Route')['Passenger_Count'].sum()
    st.bar_chart(route_demand)
    
    # Train model
    model = train_model(df)
    
    st.subheader("Predict Passenger Demand")
    
    day = st.slider("Day", 1, 31, 15)
    month = st.slider("Month", 1, 12, 6)
    holiday = st.selectbox("Holiday?", [0, 1])
    current_coaches = st.number_input("Current Coaches", min_value=1, value=10)
    
    if st.button("Predict"):
        predicted = predict_demand(model, day, month, holiday)
        st.success(f"Predicted Passenger Count: {predicted}")
        
        recommendation = recommend_resources(predicted, current_coaches)
        st.info(f"Recommendation: {recommendation}")
    