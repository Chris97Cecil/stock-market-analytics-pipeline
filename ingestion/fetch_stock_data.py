import os
from datetime import datetime

import pandas as pd
import yfinance as yf


stocks = ["AAPL", "MSFT", "GOOGL", "AMZN", "TSLA"]


def fetch_stock_data():
    all_data = []

    for ticker in stocks:

        print(f"Downloading data for {ticker}...")

        data = yf.download(ticker, period="1y", progress=False)

        # Flatten multi-index columns if needed
        if isinstance(data.columns, pd.MultiIndex):
            data.columns = [col[0] for col in data.columns]

        data.reset_index(inplace=True)

        data["symbol"] = ticker

        data = data[["Date", "Open", "High", "Low", "Close", "Volume", "symbol"]]

        all_data.append(data)

    df = pd.concat(all_data, ignore_index=True)

    print("\nPreview of downloaded data:\n")
    print(df.head())

    print("\nColumns:", df.columns.tolist())

    print("\nTotal rows downloaded:", len(df))

    print("\nUnique symbols:")
    print(df["symbol"].unique())

    return df


def save_data_locally(df):

    os.makedirs("data", exist_ok=True)

    today = datetime.today().strftime("%Y-%m-%d")

    filename = f"data/stock_data_{today}.csv"

    df.to_csv(filename, index=False)

    print(f"\nDataset saved successfully to: {filename}")


if __name__ == "__main__":

    df = fetch_stock_data()

    save_data_locally(df)