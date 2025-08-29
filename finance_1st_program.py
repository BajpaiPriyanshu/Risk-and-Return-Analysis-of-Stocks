# import yfinance as yf
# import pandas as pd
# import matplotlib.pyplot as plt



# apple = 'AAPL' 
# google= 'GOOG'
# mircrosoft= 'MSFT'
# tesla= 'TSLA'
# reliance= 'RS'

# data1 = yf.download(apple, period="15y")
# data2 = yf.download(google, period="15y")
# data3 = yf.download(mircrosoft, period="15y")
# data4 = yf.download(tesla, period="15y")
# data5 = yf.download(reliance, period="15y")


# data1.plot()
# data2.plot()
# data3.plot()
# data4.plot()
# data5.plot()

# plt.show()


import yfinance as yf
import pandas as pd
import matplotlib.pyplot as plt

# Stock tickers
tickers = ['AAPL', 'GOOG', 'MSFT', 'TSLA']  # Reliance trades in NSE, so use RELIANCE.NS

# Download data
data = yf.download(tickers, period="15y")['Close']   # Take only 'Close' prices

# Plot all in one graph
plt.figure()
for ticker in tickers:
    plt.plot(data.index, data[ticker], label=ticker)

plt.title("Stock Prices over 15 Years")
plt.xlabel("Date")
plt.ylabel("Closing Price (USD/INR)")
plt.legend()
plt.show()
