import yfinance as yf
import pandas as pd
import matplotlib.pyplot as plt

data = yf.download("RPOWER.NS", period='7y')

# print(data)

data = data[['Close']].copy()
data.rename(columns={'Close': 'Price'}, inplace=True)

data['SMA50'] = data['Price'].rolling(window=50).mean()
data['SMA200'] = data['Price'].rolling(window=200).mean()

data['Signal'] = 0
data['Signal'][50:] = (data['SMA50'][50:] > data['SMA200'][50:]).astype(int)

data['Daily Return'] = data['Price'].pct_change()

data['Strategy Return'] = data['Daily Return'] * data['Signal'].shift(1)

data['Cumulative Buy & Hold'] = (1 + data['Daily Return']).cumprod()
data['Cumulative Strategy'] = (1 + data['Strategy Return']).cumprod()

plt.figure(figsize=(12, 6))

plt.plot(data['Cumulative Buy & Hold'],
         label='Buy & Hold Strategy',
         linewidth=2,
         color='blue')

plt.plot(data['Cumulative Strategy'],
         label='Moving Average Strategy',
         linewidth=2,
         color='orange')

plt.title("Backtesting a Moving Average Crossover Strategy on Tesla (TSLA)",
          fontsize=14)

plt.xlabel("Date")
plt.ylabel("Cumulative Returns")
plt.legend()
plt.grid(True)
plt.show()
