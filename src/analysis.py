import pandas as pd
import matplotlib.pyplot as plt

# Load cleaned dataset
data = pd.read_csv("data/cleaned_stock_data.csv")

# Convert Date column to datetime
data['Date'] = pd.to_datetime(data['Date'])

# Calculate Daily Returns
data['Daily Return'] = data['Close'].pct_change()

# Calculate Volatility
volatility = data['Daily Return'].std()

# Average Daily Return
average_return = data['Daily Return'].mean()

# Print Results
print("\nAverage Daily Return:")
print(average_return)

print("\nStock Volatility:")
print(volatility)

# Plot Daily Returns
plt.figure(figsize=(14,7))

plt.plot(data['Date'], data['Daily Return'])

plt.title("Daily Return Analysis")

plt.xlabel("Date")
plt.ylabel("Daily Return")

plt.grid(True)

# Save Return Graph
plt.savefig("charts/daily_return_analysis.png")

# Show Graph
plt.show()

# Histogram of Daily Returns
plt.figure(figsize=(10,6))

plt.hist(data['Daily Return'].dropna(), bins=30)

plt.title("Return Distribution")

plt.xlabel("Daily Return")

plt.ylabel("Frequency")

# Save Histogram
plt.savefig("charts/return_distribution.png")

# Show Histogram
plt.show()

print("\nReturn and Volatility Analysis Completed Successfully!")