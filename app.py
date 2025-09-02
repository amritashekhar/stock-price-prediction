from flask import Flask, render_template, request
import numpy as np
import pandas as pd
import yfinance as yf
from datetime import datetime, timedelta
from tensorflow.keras.models import load_model
from sklearn.preprocessing import MinMaxScaler

app = Flask(__name__)

# Load trained model
model = load_model("stock.h5")

# Sequence length must match training
SEQ_LEN = 60

def predict_future(ticker):
    # Download past data
    df = yf.download(ticker, start="2022-01-01", end="2023-01-01")
    data = df[['Close']]

    # Scale data
    scaler = MinMaxScaler(feature_range=(0, 1))
    scaled_data = scaler.fit_transform(data)

    # Take last sequence for prediction
    last_seq = scaled_data[-SEQ_LEN:]

    future_predictions = []
    for _ in range(7):
        next_pred = model.predict(last_seq.reshape(1, SEQ_LEN, 1))
        future_predictions.append(next_pred[0, 0])

        # Update sequence
        last_seq = np.roll(last_seq, -1, axis=0)
        last_seq[-1] = next_pred

    # Inverse transform predictions
    future_predictions = scaler.inverse_transform(
        np.array(future_predictions).reshape(-1, 1)
    )

    # ✅ Use today’s date instead of dataset last date
    today = datetime.today().date()
    future_dates = [today + timedelta(days=i) for i in range(1, 8)]

    return list(zip(future_dates, future_predictions.flatten()))

@app.route("/", methods=["GET", "POST"])
def home():
    predictions = None
    if request.method == "POST":
        ticker = request.form["ticker"].upper()
        predictions = predict_future(ticker)
    return render_template("index.html", predictions=predictions)

if __name__ == "__main__":
    app.run(debug=True)
