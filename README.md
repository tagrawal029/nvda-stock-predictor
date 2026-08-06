# NVDA Stock Price Predictor

## About

This project uses [Prophet](https://facebook.github.io/prophet/), Meta's open-source
forecasting library, to predict NVIDIA (NVDA) stock prices based on ~2.5 years of
historical daily closing data pulled via `yfinance`. The model outputs a forecast
with confidence intervals, visualized as a plot showing historical prices, the
predicted trend, and the uncertainty range around future predictions.


A Prophet-based time-series model that forecasts NVIDIA (NVDA) stock price
using historical daily closing data.

## Usage

```bash
pip install yfinance pandas prophet matplotlib
python3 predict_nvda_stock.py
```
