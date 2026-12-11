"""Beginner-friendly loaders for the Stocks dataset."""
from pathlib import Path
import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parents[1]
DATA_ROOT = PROJECT_ROOT / "Stocks"


def load_price_data(ticker: str, data_root: Path = DATA_ROOT) -> pd.DataFrame:
    path = data_root / "raw" / "data" / ticker.upper() / "price.csv"
    if not path.exists():
        raise FileNotFoundError(f"Price file not found: {path}")
    frame = pd.read_csv(path)
    frame["Date"] = pd.to_datetime(frame["Date"], errors="coerce")
    return frame.sort_values("Date").reset_index(drop=True)


def load_market_indicators(data_root: Path = DATA_ROOT) -> pd.DataFrame:
    path = data_root / "market_indicators.csv"
    if not path.exists():
        raise FileNotFoundError(f"Market indicators file not found: {path}")
    frame = pd.read_csv(path)
    frame["Date"] = pd.to_datetime(frame["Date"], errors="coerce")
    return frame.sort_values("Date").reset_index(drop=True)


def load_technical_data(ticker: str, split: str = "train", data_root: Path = DATA_ROOT) -> pd.DataFrame:
    path = data_root / "technials" / split / "Technicals" / f"{ticker.upper()}_technicals_{split}.csv"
    if not path.exists():
        raise FileNotFoundError(f"Technical file not found: {path}")
    frame = pd.read_csv(path)
    frame["Date"] = pd.to_datetime(frame["Date"], errors="coerce")
    return frame.sort_values("Date").reset_index(drop=True)


def available_tickers(data_root: Path = DATA_ROOT) -> list[str]:
    root = data_root / "raw" / "data"
    return sorted(folder.name for folder in root.iterdir() if folder.is_dir())
