"""Forecast NVIDIA (NVDA) closing prices with Prophet and plot the result."""

import matplotlib.dates as mdates
import matplotlib.pyplot as plt
import pandas as pd
import yfinance as yf
from prophet import Prophet

TICKER = "NVDA"
HISTORY_MONTHS = 30   # about 2.5 years of daily prices
FORECAST_DAYS = 365


def load_prices(ticker: str = TICKER, months: int = HISTORY_MONTHS) -> pd.DataFrame:
    """Download daily closes and return them in the two columns Prophet expects."""
    start = pd.Timestamp.today().normalize() - pd.DateOffset(months=months)
    history = yf.Ticker(ticker).history(start=start.strftime("%Y-%m-%d"))
    if history.empty:
        raise SystemExit(f"No price data came back for {ticker}. Check your connection.")
    return pd.DataFrame(
        {"ds": history.index.tz_localize(None), "y": history["Close"].to_numpy()}
    )


def main() -> None:
    prices = load_prices()

    model = Prophet()
    model.fit(prices)
    future = model.make_future_dataframe(periods=FORECAST_DAYS)
    forecast = model.predict(future)

    fig = model.plot(forecast)
    ax = fig.gca()
    ax.xaxis.set_major_locator(mdates.MonthLocator(interval=2))
    ax.xaxis.set_major_formatter(mdates.DateFormatter("%Y-%m"))
    plt.xticks(rotation=45)
    plt.title(f"{TICKER} price forecast")
    plt.xlabel("Date")
    plt.ylabel("Price (USD)")
    plt.legend(["Historical data", "Forecast", "Uncertainty interval"])
    fig.savefig("forecast.png", dpi=150, bbox_inches="tight")

    model.plot_components(forecast)
    print(forecast[["ds", "yhat", "yhat_lower", "yhat_upper"]].tail(5))
    plt.show()


if __name__ == "__main__":
    main()
