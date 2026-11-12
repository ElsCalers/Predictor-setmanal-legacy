import streamlit as st
import pandas as pd

from src.data_loader import (
    download_data,
    load_data
)

from src.train_model import (
    train
)

from src.predict import (
    predict
)

# =====================================================
# CONFIGURACIÓN
# =====================================================

st.set_page_config(
    page_title="Random Forest Trading",
    page_icon="📈",
    layout="wide"
)

st.title("📈 Predicción Bursátil con Random Forest")

st.markdown(
    """
    Flujo de trabajo:

    1. **Adquisición** → Descarga datos desde Yahoo Finance y los guarda en GitHub.
    2. **Entrenamiento** → Entrena un modelo Random Forest y lo guarda en GitHub.
    3. **Predicción** → Carga el modelo y genera señales.
    """
)

# =====================================================
# MENÚ
# =====================================================

menu = st.sidebar.radio(
    "Selecciona una opción",
    [
        "Adquisición",
        "Entrenamiento",
        "Predicción"
    ]
)

# =====================================================
# ADQUISICIÓN
# =====================================================

if menu == "Adquisición":

    st.header("📥 Descarga de datos")

    ticker = st.text_input(
        "Ticker",
        value="AAPL"
    )

    start = st.date_input(
        "Fecha inicio",
        value=pd.to_datetime("2015-01-01")
    )

    end = st.date_input(
        "Fecha fin"
    )

    if st.button("Descargar datos"):

        try:

            with st.spinner(
                "Descargando datos..."
            ):

                df = download_data(
                    ticker=ticker,
                    start_date=str(start),
                    end_date=str(end)
                )

            st.success(
                f"✅ {len(df)} registros descargados y guardados en GitHub"
            )

            st.dataframe(
                df.tail(20)
            )

        except Exception as e:

            st.error(
                f"Error: {str(e)}"
            )

# =====================================================
# ENTRENAMIENTO
# =====================================================

elif menu == "Entrenamiento":

    st.header("🧠 Entrenamiento del modelo")

    ticker = st.text_input(
        "Ticker",
        value="AAPL"
    )

    if st.button("Entrenar modelo"):

        try:

            with st.spinner(
           
