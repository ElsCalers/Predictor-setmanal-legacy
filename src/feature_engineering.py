import pandas as pd


def add_features(df):

    df = df.copy()

    # =====================================================
    # RETORNOS
    # =====================================================

    df["ret_1d"] = df["Close"].pct_change(1)
    df["ret_5d"] = df["Close"].pct_change(5)
    df["ret_10d"] = df["Close"].pct_change(10)
    df["ret_20d"] = df["Close"].pct_change(20)
    df["ret_60d"] = df["Close"].pct_change(60)

    # =====================================================
    # MEDIAS MÓVILES
    # =====================================================

    df["sma_10"] = df["Close"].rolling(10).mean()
    df["sma_20"] = df["Close"].rolling(20).mean()
    df["sma_50"] = df["Close"].rolling(50).mean()

    df["dist_sma10"] = (
        df["Close"] / df["sma_10"] - 1
    )

    df["dist_sma20"] = (
        df["Close"] / df["sma_20"] - 1
    )

    df["trend_10_50"] = (
        df["sma_10"] / df["sma_50"] - 1
    )

    # =====================================================
    # VOLATILIDAD
    # =====================================================

    df["volatility_5"] = (
        df["ret_1d"]
        .rolling(5)
        .std()
    )

    df["volatility_20"] = (
        df["ret_1d"]
        .rolling(20)
        .std()
    )

    df["volatility_60"] = (
        df["ret_1d"]
        .rolling(60)
        .std()
    )

    # =====================================================
    # VOLUMEN
    # =====================================================

    df["volume_sma20"] = (
        df["Volume"]
        .rolling(20)
        .mean()
    )

    df["relative_volume"] = (
        df["Volume"]
        / df["volume_sma20"]
    )

    # =====================================================
    # MÁXIMOS Y MÍNIMOS
    # =====================================================

    rolling_max = (
        df["Close"]
        .rolling(60)
        .max()
    )

    rolling_min = (
        df["Close"]
        .rolling(60)
        .min()
    )

    df["dist_max_60"] = (
        df["Close"]
        / rolling_max - 1
    )

    df["dist_min_60"] = (
        df["Close"]
        / rolling_min - 1
    )

    # =====================================================
    # RSI
    # =====================================================

    delta = df["Close"].diff()

    gain = delta.where(
        delta > 0,
        0
    )

    loss = -delta.where(
        delta < 0,
        0
    )

    avg_gain = gain.rolling(14).mean()

    avg_loss = loss.rolling(14).mean()

    rs = avg_gain / avg_loss

    df["RSI"] = (
        100 - (100 / (1 + rs))
    )

    df["rsi_centered"] = (
        (df["RSI"] - 50) / 50
    )

    # =====================================================
    # TARGET
    # =====================================================

    future_return = (
        df["Close"]
        .shift(-5)
        / df["Close"] - 1
    )

    df["target"] = (
        future_return > 0
    ).astype(int)

    return df.dropna()


# =====================================================
# FEATURES UTILIZADAS
# =====================================================

FEATURES = [

    # Momentum
    "ret_1d",
    "ret_5d",
    "ret_10d",
    "ret_20d",
    "ret_60d",

    # Tendencia
    "dist_sma10",
    "dist_sma20",
    "trend_10_50",

    # Volatilidad
    "volatility_5",
    "volatility_20",
    "volatility_60",

    # Volumen
    "relative_volume",

    # Posición en rango
    "dist_max_60",
    "dist_min_60",

    # Momentum RSI
    "RSI",
    "rsi_centered"
]
