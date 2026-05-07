import yfinance as yf
import pandas as pd
from datetime import datetime

ticker = "TSLA"

start_date = "2023-01-01"
end_date = "2024-01-01"

print("Downloading stock market data...")

data = yf.download(ticker, start=start_date, end=end_date)

print("\nFirst 5 Rows:\n")
print(data.head())

file_name = f"data/{ticker}_stock_data.csv"

data.to_csv(file_name)

print(f"\nStock data saved successfully as {file_name}")