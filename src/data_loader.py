import yfinance as yf

from src.github_storage import (
    save_dataframe,
    load_dataframe
)


def download_data(
    ticker: str,
    start_date: str,
    end_date: str
):
    """
    Descarga datos desde Yahoo Finance
    y los guarda en GitHub.
    """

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
    ticker: str
):
    """
    Carga datos desde GitHub.
    """

    ticker = ticker.upper()

    return load_dataframe(
        f"{ticker}.csv"
    )

