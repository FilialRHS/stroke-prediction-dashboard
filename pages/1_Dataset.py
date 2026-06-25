
import streamlit as st
import pandas as pd

# ======================
# Load Dataset
# ======================
df = pd.read_csv("healthcare-dataset-stroke-data.csv")

# ======================
# Judul
# ======================
st.title("📊 Dataset Overview")

st.write("""
Halaman ini menampilkan informasi umum mengenai dataset
yang digunakan pada penelitian prediksi risiko stroke.
""")

# ======================
# Statistik Dataset
# ======================
col1, col2, col3, col4 = st.columns(4)

col1.metric("Jumlah Data", df.shape[0])
col2.metric("Jumlah Kolom", df.shape[1])
col3.metric("Missing BMI", df["bmi"].isnull().sum())
col4.metric("Duplikasi", df.duplicated().sum())

# ======================
# Preview Dataset
# ======================
st.markdown("---")

st.subheader("5 Data Pertama")

st.dataframe(df.head(), use_container_width=True)

# ======================
# Informasi Kolom
# ======================
st.markdown("---")

st.subheader("Informasi Kolom")

info_df = pd.DataFrame({
    "Nama Kolom": df.columns,
    "Tipe Data": df.dtypes.astype(str),
    "Missing Value": df.isnull().sum().values
})

st.dataframe(info_df, use_container_width=True)

# ======================
# Statistik Deskriptif
# ======================
st.markdown("---")

st.subheader("Statistik Deskriptif")

st.dataframe(df.describe(), use_container_width=True)
