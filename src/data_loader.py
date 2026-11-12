def download_data(
    ticker,
    start_date,
    end_date
):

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


def load_data(ticker):

    return load_dataframe(
        f"{ticker}.csv"
    )
