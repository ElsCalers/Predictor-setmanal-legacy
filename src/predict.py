import streamlit as st

from src.feature_engineering import (
    add_features,
    FEATURES
)

from src.github_storage import (
    load_model
)


def predict(df, ticker):

    ticker = ticker.upper()

    st.write("1. Antes de cargar modelo")

    model = load_model(
        f"{ticker}.pkl"
    )

    st.write("2. Modelo cargado")

    df = add_features(df)

    st.write("3. Features generadas")

    X = df[FEATURES]

    probabilities = model.predict_proba(X)
    
    st.write("4. Probabilidades calculadas")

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

