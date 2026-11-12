import yfinance as yf
import pandas as pd


def download_data(
    ticker: str,
    start_date: str,
    end_date: str
):

    df = yf.download(
        ticker,
        start=start_date,
        end=end_date,
        auto_adjust=True
    )

    df.to_csv(f"data/{ticker}.csv")

    return df


def load_data(ticker: str):

    return pd.read_csv(
        f"data/{ticker}.csv",
        index_col=0,
        parse_dates=True
    )
