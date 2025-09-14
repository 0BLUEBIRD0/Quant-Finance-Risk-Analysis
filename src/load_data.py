import os
import pandas as pd

project_root = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))

data_raw = os.path.join(project_root, "data", "raw")
data_processed = os.path.join(project_root, "data", "processed")

os.makedirs(data_processed, exist_ok=True)

def load_csv(filename: str) -> pd.DataFrame:
    """Load a CSV file from data/raw"""
    path = os.path.join(data_raw, filename)
    if not os.path.exists(path):
        raise FileNotFoundError(f"File not found: {path}")
    return pd.read_csv(path)

def save_processed(df: pd.DataFrame, filename: str):
    """Save cleaned data into data/processed"""
    path = os.path.join(data_processed, filename)
    df.to_csv(path, index=False)
    print(f"Saved: {path}")

def load_stock_data() -> dict:
    stocks_path = os.path.join(data_raw, "stock market", "stocks")
    if not os.path.exists(stocks_path):
        raise FileNotFoundError(f"Stocks folder not found: {stocks_path}")
    stock_data = {}
    for file in os.listdir(stocks_path):
        if file.endswith(".csv"):
            company = os.path.splitext(file)[0]  # filename without extension
            df = pd.read_csv(os.path.join(stocks_path, file))
            stock_data[company] = df
    print(f"Loaded {len(stock_data)} stock files")
    return stock_data

def load_financial_statements() -> pd.DataFrame:
    filename = "financial statements.csv"
    path = os.path.join(data_raw, filename)
    if not os.path.exists(path):
        raise FileNotFoundError(f"File not found: {path}")
    df = pd.read_csv(path)
    print(f"Loaded financial statements: {df.shape[0]} rows, {df.shape[1]} columns")
    return df

def load_sp500_companies() -> pd.DataFrame:
    filename = "S&P 500 companies.csv"
    path = os.path.join(data_raw, filename)
    if not os.path.exists(path):
        raise FileNotFoundError(f"File not found: {path}")
    df = pd.read_csv(path)
    print(f"Loaded S&P 500 companies: {df.shape[0]} rows, {df.shape[1]} columns")
    return df
