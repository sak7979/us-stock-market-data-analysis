import pandas as pd
from src.financial_metrics import add_price_metrics


def test_price_metrics_create_returns_and_drawdown():
    frame = pd.DataFrame({"Date": pd.date_range("2024-01-01", periods=3), "close": [100, 110, 99]})
    result = add_price_metrics(frame)
    assert result.loc[1, "daily_return"] == 0.1
    assert result["drawdown"].min() < 0
