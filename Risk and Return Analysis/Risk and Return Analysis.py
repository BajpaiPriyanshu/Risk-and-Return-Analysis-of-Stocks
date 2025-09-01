import yfinance as yf
import pandas as pd
import matplotlib.pyplot as plt

tickers= ['RELIANCE.NS', 'TCS.NS', 'TATATECH.NS', 'WIPRO.NS']

data= yf.download(tickers, period='5y')

print(data.tail())

close_prices= data['Close']

daily_returns= close_prices.pct_change()

print("\nDaily Returns: \n", daily_returns.head())

volatility = daily_returns.std()  
print("\nVolatility (Standard Deviation of Returns):\n", volatility)

correlation_matrix = daily_returns.corr()
print("\nCorrelation Matrix Between Stocks:\n", correlation_matrix)

volatility.plot(kind='bar', figsize=(8,5), title="Volatility of Stocks")
plt.ylabel("Standard Deviation of Returns")
plt.show()

import seaborn as sns
plt.figure(figsize=(8,6))
sns.heatmap(correlation_matrix, annot=True, cmap="coolwarm", center=0)
plt.title("Correlation Matrix Heatmap")
plt.show()

close_prices.plot(figsize=(10,6))
plt.title("Stock Prices Over Time")
plt.xlabel("Date")
plt.ylabel("Price (INR)")
plt.legend(title="Stocks")
plt.show()

plt.figure(figsize=(6,6))
plt.scatter(daily_returns['RELIANCE.NS'], daily_returns['TCS.NS'], alpha=0.5)
plt.title("Correlation: RELIANCE vs TCS Returns")
plt.xlabel("RELIANCE Daily Returns")
plt.ylabel("TCS Daily Returns")
plt.show()
