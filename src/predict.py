from src.feature_engineering import (
    add_features,
    FEATURES
)

from src.github_storage import (
    load_model
)


def predict(df, ticker):
    """
    Genera predicciones usando el modelo
    asociado al ticker.
    """

    ticker = ticker.upper()

    # Cargar modelo desde GitHub
    model = load_model(
        f"{ticker}.pkl"
    )

    # Generar features
    df = add_features(df)

    X = df[FEATURES]

    # Probabilidades
    probabilities = model.predict_proba(X)

    df["prob_down"] = probabilities[:, 0]
    df["prob_up"] = probabilities[:, 1]

    # Predicción binaria
    df["signal"] = model.predict(X)

    return df[
        [
            "Close",
            "prob_down",
            "prob_up",
            "signal"
        ]
    ]
