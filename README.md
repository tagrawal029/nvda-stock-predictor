# NVDA Stock Forecast

A short Python script that forecasts NVIDIA's stock price with [Prophet](https://facebook.github.io/prophet/), Meta's forecasting library.

It downloads about 2.5 years of daily closing prices, fits the model, and draws the next year with a band showing how unsure it is.

## Run it

```bash
pip install yfinance pandas prophet matplotlib
python3 predict_nvda_stock.py
```

It opens two charts, prints the last five predicted days, and saves the main chart as `forecast.png`.

This is a learning project, so please don't trade on it. Prophet only sees past prices and carries the recent trend forward. After a big drop, the forecast a year out can even go below zero.
