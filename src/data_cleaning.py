"""Small, visible cleaning steps that can also be studied in notebooks."""
import pandas as pd


def clean_price_data(frame: pd.DataFrame) -> pd.DataFrame:
    cleaned = frame.copy()
    cleaned["Date"] = pd.to_datetime(cleaned["Date"], errors="coerce")
    numeric_columns = ["open", "high", "low", "close", "volume", "dividends", "stock splits"]
    for column in numeric_columns:
        if column in cleaned:
            cleaned[column] = pd.to_numeric(cleaned[column], errors="coerce")
    cleaned = cleaned.dropna(subset=["Date", "close"]).drop_duplicates(subset=["Date"])
    invalid_price = (cleaned["close"] <= 0) | (cleaned["high"] < cleaned["low"])
    cleaned = cleaned.loc[~invalid_price].sort_values("Date").reset_index(drop=True)
    return cleaned
