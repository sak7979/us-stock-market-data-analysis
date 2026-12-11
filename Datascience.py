import pandas as pd

df = pd.read_csv("Stocks/raw/data/AAPL/price.csv")

print(df.head())
print(df.info())

# 1. Check dataset dimensions
print("Dataset Shape:", df.shape)

# 2. Get column names
print("\nColumn Names:")
print(df.columns)

# 3. Statistical summary
print("\nStatistical Summary:")
print(df.describe())

# 4. Check missing values
print("\nMissing Values:")
print(df.isnull().sum())

# 5. Check duplicate records
print("\nDuplicate Records:")
print(df.duplicated().sum())
