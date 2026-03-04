# utils/preprocessing.py
import pandas as pd

def preprocess_data(df):
    # Fill missing values
    df['Passenger_Count'] = df['Passenger_Count'].fillna(0)
    if 'Number_of_Coaches' in df.columns:
        df['Number_of_Coaches'] = df['Number_of_Coaches'].fillna(1)
    # Convert Date column to datetime
    if 'Date' in df.columns:
        df['Date'] = pd.to_datetime(df['Date'], errors='coerce')
    return df