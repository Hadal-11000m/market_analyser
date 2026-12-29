import twelvedata as td

# Initialize client with your API key
td = td.TDClient(apikey="api_key")

# Get latest price for Apple
price = td.price(symbol="AAPL").as_json()

print(price)