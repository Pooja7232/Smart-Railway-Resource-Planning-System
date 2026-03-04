# utils/forecasting.py
from sklearn.ensemble import RandomForestRegressor
import pandas as pd

def train_model(df):
    # Simple model using day, month, holiday to predict passenger count
    df['Day'] = df['Date'].dt.day
    df['Month'] = df['Date'].dt.month
    features = ['Day', 'Month', 'Holiday'] if 'Holiday' in df.columns else ['Day', 'Month']
    X = df[features]
    y = df['Passenger_Count']
    model = RandomForestRegressor(n_estimators=100, random_state=42)
    model.fit(X, y)
    return model

def predict_demand(model, day, month, holiday):
    return int(model.predict([[day, month, holiday]])[0])