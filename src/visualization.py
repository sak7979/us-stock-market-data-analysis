"""Reusable charts. Each function returns an Axes so notebooks can explain it."""
from pathlib import Path
import matplotlib.pyplot as plt
import seaborn as sns


def save_figure(figure, filename: str, output_dir: Path):
    output_dir.mkdir(parents=True, exist_ok=True)
    figure.tight_layout()
    figure.savefig(output_dir / filename, dpi=150, bbox_inches="tight")


def price_chart(frame, ticker: str):
    figure, axis = plt.subplots(figsize=(12, 5))
    axis.plot(frame["Date"], frame["close"], label=f"{ticker} close")
    axis.set(title=f"{ticker} historical closing price", xlabel="Date", ylabel="Price")
    axis.legend()
    return figure, axis


def returns_distribution(frame, ticker: str):
    figure, axis = plt.subplots(figsize=(9, 5))
    sns.histplot(frame["daily_return"].dropna(), kde=True, ax=axis)
    axis.set(title=f"{ticker} daily returns distribution", xlabel="Daily return")
    return figure, axis
