import pandas as pd

# Load cleaned dataset
data = pd.read_csv("data/cleaned_stock_data.csv")

# Calculate statistics
highest_price = data['Close'].max()

lowest_price = data['Close'].min()

average_price = data['Close'].mean()

# Daily returns
data['Daily Return'] = data['Close'].pct_change()

average_return = data['Daily Return'].mean()

# Volatility
volatility = data['Daily Return'].std()

# Create report text
report = f"""
========================================
 STOCK MARKET DATA ANALYSIS REPORT
========================================

1. Highest Closing Price:
{highest_price}

2. Lowest Closing Price:
{lowest_price}

3. Average Closing Price:
{average_price}

4. Average Daily Return:
{average_return}

5. Stock Volatility:
{volatility}

========================================
 ANALYSIS INSIGHTS
========================================

- The stock showed fluctuations over the selected period.

- Moving average analysis indicated overall trend behavior.

- Volatility analysis helped estimate investment risk.

- Positive daily returns indicate potential growth periods.

- This analysis can support investment research and market tracking.

========================================
 END OF REPORT
========================================
"""

# Print report
print(report)

# Save report to text file
with open("reports/final_stock_analysis_report.txt", "w") as file:
    file.write(report)

print("Final report generated successfully!")