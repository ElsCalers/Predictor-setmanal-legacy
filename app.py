import streamlit as st
import pandas as pd

from src.data_loader import (
    download_data,
    load_data
)

from src.train_model import train
from src.predict import predict


# ===================================================
# CONFIGURACIÓN
# ===================================================

st.set_page_config(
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

    st.header("Descarga de datos")

    ticker = st.text_input(
        "Ticker",
        "AAPL"
    )

    start = st.date_input(
        "Inicio",
        value=pd.to_datetime("2021-01-01")
    )

    end = st.date_input(
        "Fin",
        value=pd.Timestamp.today()
    )

    if st.button("Descargar"):

        try:

            with st.spinner(
                "Descargando datos..."
            ):

                df = download_data(
                    ticker,
                    str(start),
                    str(end)
                )

            st.success(
                f"{len(df)} registros descargados y guardados en GitHub"
            )

            st.dataframe(
                df.tail(20)
            )

        except Exception as e:

            st.error(
                f"Error: {str(e)}"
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

        try:

            with st.spinner(
                "Cargando datos..."
            ):

                df = load_data(
                    ticker
                )

            with st.spinner(
                "Entrenando modelo..."
            ):

                accuracy = train(
                    df,
                    ticker
                )

            st.success(
                f"Modelo {ticker.upper()} entrenado y guardado en GitHub"
            )

            st.metric(
                label="Accuracy",
                value=f"{accuracy:.3f}"
            )

        except Exception as e:

            st.error(
                f"Error: {str(e)}"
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

        try:

            with st.spinner(
                "Generando predicciones..."
            ):

                st.write("antes de load_data")
                df = load_data(
                    ticker
                )
                st.write ("antes de predict")
                result = predict(
                    df,
                    ticker
                )
                st.write ("después de predict")

            st.dataframe(
                result.tail(20)
            )

            latest = result.iloc[-1]

            col1, col2 = st.columns(2)

            with col1:

                st.metric(
                    "Probabilidad suba",
                    f"{latest['prob_up']:.2%}"
                )

            with col2:

                st.metric(
                    "Probabilidad baje",
                    f"{latest['prob_down']:.2%}"
                )

            if int(latest["signal"]) == 1:

                st.success(
                    "📈 SEÑAL COMPRA"
                )

            else:

                st.error(
                    "📉 SEÑAL VENTA"
                )

        except Exception as e:

            st.error(
                f"Error: {str(e)}"
            )
