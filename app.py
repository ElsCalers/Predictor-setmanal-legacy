import streamlit as st
import yfinance as yf

st.title("📈 Cotitzacions")

ticker = st.text_input("Ticker", "AAPL")

if ticker:
    data = yf.download(ticker, period="1y")

    if not data.empty:
        st.subheader(ticker.upper())

        ultima = float(data["Close"].iloc[-1].iloc[0])
        st.metric("Últim preu", f"{ultima:.2f}")

        st.line_chart(data["Close"])
    else:
        st.warning("No s'han trobat dades.")
