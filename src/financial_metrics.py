"""Financial metrics calculated from historical closing prices."""
import pandas as pd
import numpy as np


def add_price_metrics(frame: pd.DataFrame) -> pd.DataFrame:
    result = frame.copy().sort_values("Date").reset_index(drop=True)
    result["daily_return"] = result["close"].pct_change()
    result["cumulative_return"] = (1 + result["daily_return"].fillna(0)).cumprod() - 1
    for window in (20, 50, 200):
        result[f"moving_average_{window}"] = result["close"].rolling(window).mean()
    result["daily_volatility"] = result["daily_return"].rolling(20).std()
    result["drawdown"] = result["close"] / result["close"].cummax() - 1
    return result


def annualized_volatility(frame: pd.DataFrame) -> float:
    return float(frame["daily_return"].std() * np.sqrt(252))


def maximum_drawdown(frame: pd.DataFrame) -> float:
    return float(frame["drawdown"].min())
