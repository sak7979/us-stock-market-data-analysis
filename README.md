# US Stock Market Data Analysis

A beginner-friendly Pandas, NumPy, Matplotlib, Seaborn and scikit-learn project using the supplied historical stock dataset. The original `Stocks/` directory is preserved and is never edited.

## Setup

From this directory:

```powershell
py -3.13 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m pip install ipykernel
python -m ipykernel install --user --name stock-analysis
jupyter notebook notebooks
```

If `py` is unavailable, use your installed Python 3.13 executable with `-m venv .venv`. Run notebooks from the project root so relative paths work. The dataset uses the original spelling `technials`; do not rename it.

## Study order

1. `01_data_understanding`: inspect files, columns, dates, types and data quality.
2. `02_data_cleaning`: make explicit, reproducible cleaning decisions.
3. `03_exploratory_data_analysis`: explore prices, volume, returns, distributions and unusual movements.
4. `04_financial_analysis`: calculate returns, moving averages, volatility and drawdown.
5. `05_company_comparison`: compare AAPL, MSFT, NVDA, GOOGL, AMZN and META where files exist.
6. `06_machine_learning`: predict next-day direction with chronological splits and simple models.

Charts are saved to `outputs/charts/`. Technical columns are inspected before use; the supplied technical files include RSI, MACD, Bollinger-related columns, moving-average signals and volume indicators. Financial predictions are educational and are not investment advice.

## Limitations

Historical prices do not guarantee future results. The dataset ends in 2022-06-29 for the inspected price files. Technical train/test ranges and available tickers can differ. The ML notebook uses a small feature set and chronological validation, but market regime changes, transaction costs and other real-world effects are not modeled.

## Dataset Source

This project uses the **US Stock Market Data** dataset published by Mohammed Obeidat on Kaggle.

- **Dataset:** US Stock Market Data
- **Publisher:** Mohammed Obeidat
- **Source:** [Kaggle – US Stock Market Data](https://www.kaggle.com/datasets/mohammedobeidat/us-stock-market-data)

### Download Instructions

1. Visit the Kaggle dataset page linked above.
2. Download the dataset ZIP file.
3. Extract the contents into the project root directory.
4. Ensure the extracted folder is named `Stocks`.

Expected local structure:

```text
Datascience/
├── Stocks/
│   ├── fundamentals/
│   ├── raw/
│   ├── technials/
│   └── market_indicators.csv
├── notebooks/
├── src/
└── README.md
```

**Note:** The original dataset is not included in this GitHub repository. Download it separately from Kaggle before running the notebooks.

Please refer to the Kaggle dataset page for its licence and usage conditions.

## Project Status

This project is under development. The notebooks are organized
to cover data understanding, cleaning, exploratory analysis,
financial metrics, company comparisons and machine learning.
