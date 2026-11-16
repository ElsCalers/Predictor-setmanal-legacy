from src.feature_engineering import (
    add_features,
    FEATURES
)

from src.github_storage import (
    load_model
)


def predict(df, ticker):

    ticker = ticker.upper()

    print("1. Antes de cargar modelo")

    model = load_model(
        f"{ticker}.pkl"
    )

    print("2. Modelo cargado")

    df = add_features(df)

    print("3. Features generadas")

    X = df[FEATURES]

    probabilities = model.predict_proba(X)

    print("4. Probabilidades calculadas")

    df["prob_down"] = probabilities[:, 0]
    df["prob_up"] = probabilities[:, 1]

    df["signal"] = model.predict(X)

    return df[
        [
            "Close",
            "prob_down",
            "prob_up",
            "signal"
        ]
    ]

