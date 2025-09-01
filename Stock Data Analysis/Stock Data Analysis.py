import yfinance as yf
import matplotlib.pyplot as plt
import pandas as pd

tickers= ['AAPL', 'GOOG'] 

data= yf.download(tickers, period="5y")

print(data.head())

close_prices = data['Close']

daily_returns = close_prices.pct_change()

print("\nDaily Returns:\n", daily_returns.head())

weekly_prices = close_prices.resample('W').last()
weekly_returns = weekly_prices.pct_change()

print("\nWeekly Returns:\n", weekly_returns.head())

results = pd.concat({
    'Close': close_prices, 
    'Daily Return': daily_returns
    }, axis=1)
results_weekly = pd.concat({
    'Weekly Close': weekly_prices, 
    'Weekly Return': weekly_returns
    }, axis=1)

print("\nDaily Data with Returns:\n", results.head())
print("\nWeekly Data with Returns:\n", results_weekly.head())


plt.figure(figsize=(12,6))

plt.plot(close_prices.index, close_prices['AAPL'], label='AAPL Closing Price', color='blue')
plt.plot(close_prices.index, close_prices['GOOG'], label='GOOG Closing Price', color='green')


period_data_aapl = close_prices.loc['2023-01-01':, 'AAPL']
plt.plot(period_data_aapl.index, period_data_aapl, label="AAPL Specific Period Trend", color='orange', linewidth=2)

plt.title("Stock Price Trend (1 Year)")
plt.xlabel("Date")
plt.ylabel("Closing Price (USD)")
plt.legend()
plt.grid(True)
plt.show()

close_prices['AAPL_50MA'] = close_prices['AAPL'].rolling(window=50).mean()
close_prices['AAPL_200MA'] = close_prices['AAPL'].rolling(window=200).mean()

plt.figure(figsize=(12,6))
plt.plot(close_prices.index, close_prices['AAPL'], label='AAPL Closing Price', color='blue')
plt.plot(close_prices.index, close_prices['AAPL_50MA'], label='50-Day MA', color='red', linestyle='--')
plt.plot(close_prices.index, close_prices['AAPL_200MA'], label='200-Day MA', color='purple', linestyle='--')

plt.title("AAPL Moving Averages (50 & 200 Days)")
plt.xlabel("Date")
plt.ylabel("Closing Price (USD)")
plt.legend()
plt.grid(True)
plt.show()

signals = pd.DataFrame(index=close_prices.index)
signals['Close'] = close_prices['AAPL']
signals['50MA'] = close_prices['AAPL_50MA']
signals['200MA'] = close_prices['AAPL_200MA']

signals['Signal'] = 0
signals.loc[signals.index[50]:, 'Signal'] = (signals['50MA'][50:] > signals['200MA'][50:]).astype(int)

signals['Position'] = signals['Signal'].diff()

plt.figure(figsize=(12,6))
plt.plot(signals.index, signals['Close'], label='AAPL Closing Price', alpha=0.6, color='blue')
plt.plot(signals.index, signals['50MA'], label='50-Day MA', color='red', linestyle='--')
plt.plot(signals.index, signals['200MA'], label='200-Day MA', color='purple', linestyle='--')


plt.scatter(signals.loc[signals['Position'] == 1].index,
            signals['Close'][signals['Position'] == 1],
            marker='^', s=120, color='g', label='Buy Signal')

plt.scatter(signals.loc[signals['Position'] == -1].index,
            signals['Close'][signals['Position'] == -1],
            marker='v', s=120, color='r', label='Sell Signal')

plt.title("AAPL SMA Crossover Trading Signals")
plt.xlabel("Date")
plt.ylabel("Price (USD)")
plt.legend()
plt.grid(True)
plt.show()

close_prices['GOOG_50MA'] = close_prices['GOOG'].rolling(window=50).mean()
close_prices['GOOG_200MA'] = close_prices['GOOG'].rolling(window=200).mean()

plt.figure(figsize=(12,6))
plt.plot(close_prices.index, close_prices['GOOG'], label='GOOG Closing Price', color='green')
plt.plot(close_prices.index, close_prices['GOOG_50MA'], label='50-Day MA', color='red', linestyle='--')
plt.plot(close_prices.index, close_prices['GOOG_200MA'], label='200-Day MA', color='purple', linestyle='--')

plt.title("GOOG Moving Averages (50 & 200 Days)")
plt.xlabel("Date")
plt.ylabel("Closing Price (USD)")
plt.legend()
plt.grid(True)
plt.show()

signals_goog = pd.DataFrame(index=close_prices.index)
signals_goog['Close'] = close_prices['GOOG']
signals_goog['50MA'] = close_prices['GOOG_50MA']
signals_goog['200MA'] = close_prices['GOOG_200MA']

signals_goog['Signal'] = 0
signals_goog.loc[signals_goog.index[50]:, 'Signal'] = (signals_goog['50MA'][50:] > signals_goog['200MA'][50:]).astype(int)

signals_goog['Position'] = signals_goog['Signal'].diff()

plt.figure(figsize=(12,6))
plt.plot(signals_goog.index, signals_goog['Close'], label='GOOG Closing Price', alpha=0.6, color='green')
plt.plot(signals_goog.index, signals_goog['50MA'], label='50-Day MA', color='red', linestyle='--')
plt.plot(signals_goog.index, signals_goog['200MA'], label='200-Day MA', color='purple', linestyle='--')

plt.scatter(signals_goog.loc[signals_goog['Position'] == 1].index,
            signals_goog['Close'][signals_goog['Position'] == 1],
            marker='^', s=120, color='g', label='Buy Signal')

plt.scatter(signals_goog.loc[signals_goog['Position'] == -1].index,
            signals_goog['Close'][signals_goog['Position'] == -1],
            marker='v', s=120, color='r', label='Sell Signal')

plt.title("GOOG SMA Crossover Trading Signals")
plt.xlabel("Date")
plt.ylabel("Price (USD)")
plt.legend()
plt.grid(True)
plt.show()

close_prices['GOOG_50MA'] = close_prices['GOOG'].rolling(window=50).mean()
close_prices['GOOG_200MA'] = close_prices['GOOG'].rolling(window=200).mean()


signals_aapl = pd.DataFrame(index=close_prices.index)
signals_aapl['Close'] = close_prices['AAPL']
signals_aapl['50MA'] = close_prices['AAPL_50MA']
signals_aapl['200MA'] = close_prices['AAPL_200MA']
signals_aapl['Signal'] = 0
signals_aapl.loc[signals_aapl.index[50]:, 'Signal'] = (signals_aapl['50MA'][50:] > signals_aapl['200MA'][50:]).astype(int)
signals_aapl['Position'] = signals_aapl['Signal'].diff()


signals_goog = pd.DataFrame(index=close_prices.index)
signals_goog['Close'] = close_prices['GOOG']
signals_goog['50MA'] = close_prices['GOOG_50MA']
signals_goog['200MA'] = close_prices['GOOG_200MA']
signals_goog['Signal'] = 0
signals_goog.loc[signals_goog.index[50]:, 'Signal'] = (signals_goog['50MA'][50:] > signals_goog['200MA'][50:]).astype(int)
signals_goog['Position'] = signals_goog['Signal'].diff()

plt.figure(figsize=(14,7))


plt.plot(signals_aapl.index, signals_aapl['Close'], label='AAPL Closing Price', color='blue', alpha=0.6)
plt.plot(signals_aapl.index, signals_aapl['50MA'], label='AAPL 50-Day MA', color='blue', linestyle='--')
plt.plot(signals_aapl.index, signals_aapl['200MA'], label='AAPL 200-Day MA', color='navy', linestyle='--')

plt.scatter(signals_aapl.loc[signals_aapl['Position'] == 1].index,
            signals_aapl['Close'][signals_aapl['Position'] == 1],
            marker='^', s=120, color='lime', label='AAPL Buy Signal')
plt.scatter(signals_aapl.loc[signals_aapl['Position'] == -1].index,
            signals_aapl['Close'][signals_aapl['Position'] == -1],
            marker='v', s=120, color='red', label='AAPL Sell Signal')


plt.plot(signals_goog.index, signals_goog['Close'], label='GOOG Closing Price', color='green', alpha=0.6)
plt.plot(signals_goog.index, signals_goog['50MA'], label='GOOG 50-Day MA', color='darkgreen', linestyle='--')
plt.plot(signals_goog.index, signals_goog['200MA'], label='GOOG 200-Day MA', color='olive', linestyle='--')

plt.scatter(signals_goog.loc[signals_goog['Position'] == 1].index,
            signals_goog['Close'][signals_goog['Position'] == 1],
            marker='^', s=120, color='cyan', label='GOOG Buy Signal')
plt.scatter(signals_goog.loc[signals_goog['Position'] == -1].index,
            signals_goog['Close'][signals_goog['Position'] == -1],
            marker='v', s=120, color='orange', label='GOOG Sell Signal')


plt.title("AAPL vs GOOG SMA Crossover Trading Signals")
plt.xlabel("Date")
plt.ylabel("Price (USD)")
plt.legend(loc="best")
plt.grid(True)
plt.show()


