import yfinance as yf
import matplotlib.pyplot as plt
import json

nasdaq=yf.Ticker("^IXIC")

nasdaq_data=yf.download(["^IXIC"],period="1y") # pandas dataframe
print(nasdaq_data.keys())

print(nasdaq_data["Close"])

plt.plot(nasdaq_data["Close"])

plt.show()