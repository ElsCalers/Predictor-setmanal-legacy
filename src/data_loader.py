import yfinance as yf

from src.github_storage import (
    save_dataframe,
    load_dataframe
)


def download_data(
    ticker,
    start_date,
    end_date
):

    ticker = ticker.upper()

    df = yf.download(
        ticker,
        start=start_date,
        end=end_date,
        auto_adjust=True
    )

    save_dataframe(
        df,
        f"{ticker}.csv"
    )

    return df


def load_data(
    ticker
):

    ticker = ticker.upper()

    return load_dataframe(
        f"{ticker}.csv"
    )
