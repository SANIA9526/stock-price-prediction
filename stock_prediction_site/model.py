import yfinance as yf
import pandas as pd
import numpy as np
from sklearn.linear_model import LinearRegression
from sklearn.preprocessing import MinMaxScaler

def predict_price(stock_symbol):

    # Download stock data
    data = yf.download(stock_symbol, start="2018-01-01", end="2024-01-01")

    # Convert to pandas DataFrame
    data = pd.DataFrame(data)

    # Remove missing values
    data = data.dropna()

    # Select features and target
    X = data[['Open', 'High', 'Low', 'Volume']]
    y = data['Close']

    # Scale the data
    scaler = MinMaxScaler()
    X_scaled = scaler.fit_transform(X)

    # Train model
    model = LinearRegression()
    model.fit(X_scaled, y)

    # Take latest row
    latest_data = X.iloc[-1:].values

    # Scale latest data
    latest_scaled = scaler.transform(latest_data)

    # Predict price
    prediction = model.predict(latest_scaled)

    return round(prediction[0][0], 2)

