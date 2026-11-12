import pandas as pd


def add_features(df):

    df = df.copy()

    df["ret_1d"] = df["Close"].pct_change()
    df["ret_5d"] = df["Close"].pct_change(5)

    df["sma_10"] = df["Close"].rolling(10).mean()
    df["sma_20"] = df["Close"].rolling(20).mean()

    df["dist_sma10"] = df["Close"] / df["sma_10"] - 1
    df["dist_sma20"] = df["Close"] / df["sma_20"] - 1

    df["volatility"] = (
        df["ret_1d"]
        .rolling(20)
        .std()
    )

    delta = df["Close"].diff()

    gain = delta.where(delta > 0, 0)
    loss = -delta.where(delta < 0, 0)

    avg_gain = gain.rolling(14).mean()
    avg_loss = loss.rolling(14).mean()

    rs = avg_gain / avg_loss

    df["RSI"] = 100 - (100 / (1 + rs))

    future_return = (
        df["Close"].shift(-5)
        / df["Close"] - 1
    )

    df["target"] = (
        future_return > 0
    ).astype(int)

    return df.dropna()


FEATURES = [
    "ret_1d",
    "ret_5d",
    "dist_sma10",
    "dist_sma20",
    "volatility",
    "RSI"
]
