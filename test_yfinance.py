import yfinance as yf

print("Testing yfinance...")
try:
    data = yf.download("INFY.NS", start="2023-01-01", end="2023-12-31")
    if data is not None and not data.empty:
        print("Successfully fetched data:")
        print(data.head())
    else:
        print("Failed to fetch data, or no data returned.")
except Exception as e:
    print(f"An error occurred: {e}")
