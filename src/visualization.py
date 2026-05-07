import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load datasets
aapl = pd.read_csv("data/AAPL_stock_data.csv", skiprows=2)
tsla = pd.read_csv("data/TSLA_stock_data.csv", skiprows=2)
tcs = pd.read_csv("data/TCS.NS_stock_data.csv", skiprows=2)

# Rename columns
columns = ['Date', 'Close', 'High', 'Low', 'Open', 'Volume']

aapl.columns = columns
tsla.columns = columns
tcs.columns = columns

# Convert dates
aapl['Date'] = pd.to_datetime(aapl['Date'])
tsla['Date'] = pd.to_datetime(tsla['Date'])
tcs['Date'] = pd.to_datetime(tcs['Date'])

# Set plot style
sns.set()

# Create figure
plt.figure(figsize=(14,7))

# Plot stock closing prices
plt.plot(aapl['Date'], aapl['Close'], label='AAPL')
plt.plot(tsla['Date'], tsla['Close'], label='TSLA')
plt.plot(tcs['Date'], tcs['Close'], label='TCS')

# Titles and labels
plt.title("Multiple Stock Price Comparison")

plt.xlabel("Date")
plt.ylabel("Closing Price")

# Legend
plt.legend()

# Grid
plt.grid(True)

# Save chart
plt.savefig("charts/multiple_stock_comparison.png")

# Show graph
plt.show()

print("\nMultiple Stock Visualization Completed Successfully!")