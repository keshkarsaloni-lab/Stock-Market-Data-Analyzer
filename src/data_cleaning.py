import pandas as pd

# Load CSV file
data = pd.read_csv("data/AAPL_stock_data.csv", skiprows=2)

# Add proper column names
data.columns = ['Date', 'Close', 'High', 'Low', 'Open', 'Volume']

# Show first 5 rows
print("\nFirst 5 Rows:\n")
print(data.head())

# Dataset info
print("\nDataset Information:\n")
print(data.info())

# Check missing values
print("\nMissing Values:\n")
print(data.isnull().sum())

# Remove missing values
data.dropna(inplace=True)

# Remove duplicate rows
data.drop_duplicates(inplace=True)

# Convert Date column to datetime
data['Date'] = pd.to_datetime(data['Date'])

# Reset index
data.reset_index(drop=True, inplace=True)

# Save cleaned dataset
data.to_csv("data/cleaned_stock_data.csv", index=False)

print("\nData cleaning completed successfully!")