import pandas as pd
import os
import numpy as np

def get_historical_data(ticker, start_date=None, end_date=None):
    """
    Fetches historical stock data from a local CSV file.
    """
    try:
        filename = f"{ticker}.csv"
        if not os.path.exists(filename):
            print(f"Data file not found: {filename}")
            return None
        data = pd.read_csv(filename, index_col='Date', parse_dates=True)
        if start_date and end_date:
            data = data.loc[start_date:end_date]
        if data.empty:
            print(f"No data found for ticker {ticker} in the specified date range.")
            return None
        return data
    except Exception as e:
        print(f"An error occurred while reading data for {ticker}: {e}")
        return None

def percentage_change_strategy(data, threshold=1.0):
    """
    Implements a simple strategy based on daily percentage change.
    """
    if data is None:
        return None
    try:
        df = data.copy()
        df['daily_pct_change'] = df['Close'].pct_change() * 100
        df['signal'] = np.where(df['daily_pct_change'] > threshold, 1, 0)
        df['signal'] = np.where(df['daily_pct_change'] < -threshold, -1, df['signal'])
        return df
    except Exception as e:
        print(f"An error occurred during strategy calculation: {e}")
        return None

def backtest_strategy(strategy_df, initial_cash=100000.0):
    """
    Performs a simple backtest of a trading strategy.
    This backtester assumes a 'single position at a time' model.
    It buys on signal 1 and sells everything on signal -1.
    """
    if strategy_df is None:
        return None

    try:
        df = strategy_df.copy()
        cash = float(initial_cash)
        shares = 0.0
        portfolio_values = []

        for index, row in df.iterrows():
            # Buy signal and not already in a position
            if row['signal'] == 1 and cash > 0:
                shares_to_buy = cash / row['Close']
                shares += shares_to_buy
                cash = 0.0

            # Sell signal and in a position
            elif row['signal'] == -1 and shares > 0:
                cash += shares * row['Close']
                shares = 0.0

            # Calculate the current portfolio value and append to list
            current_value = cash + (shares * row['Close'])
            portfolio_values.append(current_value)

        df['portfolio_value'] = portfolio_values
        final_value = df['portfolio_value'].iloc[-1]
        total_return = (final_value - initial_cash) / initial_cash * 100

        results = {
            'final_portfolio_value': final_value,
            'total_return_pct': total_return,
            'performance_df': df
        }

        return results
    except Exception as e:
        print(f"An error occurred during backtesting: {e}")
        return None
