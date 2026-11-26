# NVDA Stock Price Predictor

A time-series model that forecasts NVIDIA (NVDA) stock prices using [Prophet](https://facebook.github.io/prophet/), Meta's open-source forecasting library.

The script pulls about 2.5 years of daily closing prices with `yfinance`, fits a Prophet model, and plots the forecast. The chart shows the historical prices, the predicted trend, and the confidence interval around future prices.

## Run it

```bash
pip install yfinance pandas prophet matplotlib
python3 predict_nvda_stock.py
```

This is a learning project, not financial advice.
