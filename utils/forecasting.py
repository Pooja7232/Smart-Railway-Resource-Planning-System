from sklearn.linear_model import LinearRegression
import numpy as np

def train_model(df):
    X = df[['Day', 'Month', 'Holiday']]
    y = df['Passenger_Count']
    
    model = LinearRegression()
    model.fit(X, y)
    
    return model

def predict_demand(model, day, month, holiday):
    prediction = model.predict([[day, month, holiday]])
    return int(prediction[0])