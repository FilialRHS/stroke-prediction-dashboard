
import streamlit as st

st.set_page_config(
    page_title="Stroke Prediction Dashboard",
    page_icon="🩺",
    layout="wide"
)

st.title("🩺 Stroke Prediction Dashboard")

st.markdown("""
## Selamat Datang

Dashboard ini dibuat untuk melakukan **prediksi risiko stroke**
menggunakan algoritma **Gaussian Naïve Bayes**.

Silakan pilih menu pada **sidebar sebelah kiri** untuk melihat:

- 📊 Dataset Overview
- 📈 Exploratory Data Analysis
- 🤖 Prediction
- 📉 Model Evaluation
- ℹ️ About
""")

st.info("Gunakan menu di sidebar untuk berpindah halaman.")
