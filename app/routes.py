from flask import render_template, request
from app import app
from app.models import get_historical_data, percentage_change_strategy, backtest_strategy

@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        ticker = request.form.get('ticker')
        if not ticker:
            return render_template('index.html', error="Ticker symbol is required.")

        if ticker.upper() != 'INFY.NS':
            return render_template('index.html',
                                   error=f"Sorry, only INFY.NS is supported in this demo.",
                                   ticker=ticker)

        initial_cash = 100000.0
        data = get_historical_data(ticker)

        if data is None:
            return render_template('index.html', error=f"Could not find data file for {ticker}.")

        strategy_df = percentage_change_strategy(data, threshold=1.0)
        results = backtest_strategy(strategy_df, initial_cash)

        if results:
            return render_template('index.html',
                                   results=results,
                                   ticker=ticker,
                                   initial_cash=initial_cash)
        else:
            return render_template('index.html', error="Failed to get backtest results.")

    # This is for the GET request
    return render_template('index.html')
