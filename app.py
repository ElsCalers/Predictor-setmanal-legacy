import streamlit as st
import pandas as pd

from src.data_loader import (
    download_data,
    load_data
)

from src.train_model import train
from src.predict import predict

st.set_page_config (
    page_title="Random Forest Trading",
    layout="wide"
)

st.title("📈 Random Forest Trading")

menu = st.sidebar.radio(
    "Menú",
    [
        "Adquisición",
        "Entrenamiento",
        "Predicción"
    ]
)

# ===================================================
# ADQUISICIÓN
# ===================================================

if menu == "Adquisición":

    st.header(
        "Descarga de datos"
    )

    ticker = st.text_input(
        "Ticker",
        "AAPL"
    )

    start = st.date_input(
        "Inicio",
        pd.to_datetime(
            "2015-01-01"
        )
    )

    end = st.date_input(
        "Fin"
    )

    if st.button(
        "Descargar"
    ):

        df = download_data(
            ticker,
            str(start),
            str(end)
        )

        st.success(
            f"{len(df)} registros descargados"
        )

        st.dataframe(
            df.tail()
        )

# ===================================================
# ENTRENAMIENTO
# ===================================================

elif menu == "Entrenamiento":

    st.header(
        "Entrenar modelo"
    )

    ticker = st.text_input(
        "Ticker",
        "AAPL"
    )

    if st.button(
        "Entrenar"
    ):

        df = load_data(
            ticker
        )

        accuracy = train(df)

        st.success(
            f"Accuracy: {accuracy:.3f}"
        )

# ===================================================
# PREDICCIÓN
# ===================================================

elif menu == "Predicción":

    st.header(
        "Predicciones"
    )

    ticker = st.text_input(
        "Ticker",
        "AAPL"
    )

    if st.button(
        "Generar"
    ):

        df = load_data(
            ticker
        )

        result = predict(df)

        st.dataframe(
            result.tail(20)
        )

        latest = result.iloc[-1]

        st.metric(
            "Probabilidad suba",
            f"{latest['prob_up']:.2%}"
        )

        st.metric(
            "Probabilidad baje",
            f"{latest['prob_down']:.2%}"
        )

        if latest["signal"] == 1:

            st.success(
                "SEÑAL COMPRA"
            )

        else:

            st.error(
                "SEÑAL VENTA"
            )
