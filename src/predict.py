from src.feature_engineering import (
    add_features,
    FEATURES
)

from src.github_storage import (
    load_model
)


def predict(df, ticker):

    ticker = ticker.upper()

    model = load_model(
        f"{ticker}.pkl"
    )

    df = add_features(df)

    X = df[FEATURES]

    probs = model.predict_proba(X)

    df["prob_down"] = probs[:, 0]
    df["prob_up"] = probs[:, 1]

    df["signal"] = model.predict(X)

    return df[
        [
            "Close",
            "prob_down",
            "prob_up",
            "signal"
        ]
    ]
