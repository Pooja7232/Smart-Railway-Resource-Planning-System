import pandas as pd

def preprocess_data(df):
    df['Date'] = pd.to_datetime(df['Date'])
    df['Day'] = df['Date'].dt.day
    df['Month'] = df['Date'].dt.month
    df['Year'] = df['Date'].dt.year
    
    df['Occupancy_Per_Coach'] = df['Passenger_Count'] / df['Number_of_Coaches']
    
    return df