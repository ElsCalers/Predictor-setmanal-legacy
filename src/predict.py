import pickle

from src.feature_engineering import (
    add_features,
    FEATURES
)


def predict(df):

    with open(
        "models/model.pkl",
        "rb"
    ) as f:

        model = pickle.load(f)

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
