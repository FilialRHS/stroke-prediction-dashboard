
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# ======================
# Load Dataset
# ======================
df = pd.read_csv("healthcare-dataset-stroke-data.csv")

# ======================
# Judul
# ======================
st.title("📈 Exploratory Data Analysis")

st.write("""
Visualisasi data untuk memahami karakteristik dataset
yang digunakan pada penelitian prediksi stroke.
""")

# ======================
# Baris 1
# ======================
col1, col2 = st.columns(2)

with col1:

    st.subheader("Stroke vs Tidak Stroke")

    fig, ax = plt.subplots(figsize=(6,4))

    sns.countplot(
        data=df,
        x="stroke",
        ax=ax
    )

    ax.set_xticklabels(["Tidak Stroke","Stroke"])

    st.pyplot(fig)

with col2:

    st.subheader("Distribusi Gender")

    fig, ax = plt.subplots(figsize=(6,4))

    sns.countplot(
        data=df,
        x="gender",
        ax=ax
    )

    st.pyplot(fig)

# ======================
# Baris 2
# ======================

col1, col2 = st.columns(2)

with col1:

    st.subheader("Hypertension")

    fig, ax = plt.subplots(figsize=(6,4))

    sns.countplot(
        data=df,
        x="hypertension",
        ax=ax
    )

    ax.set_xticklabels(["Tidak","Ya"])

    st.pyplot(fig)

with col2:

    st.subheader("Heart Disease")

    fig, ax = plt.subplots(figsize=(6,4))

    sns.countplot(
        data=df,
        x="heart_disease",
        ax=ax
    )

    ax.set_xticklabels(["Tidak","Ya"])

    st.pyplot(fig)

# ======================
# Baris 3
# ======================

col1, col2 = st.columns(2)

with col1:

    st.subheader("Distribusi Umur")

    fig, ax = plt.subplots(figsize=(6,4))

    sns.histplot(
        df["age"],
        bins=20,
        kde=True
    )

    st.pyplot(fig)

with col2:

    st.subheader("Distribusi BMI")

    fig, ax = plt.subplots(figsize=(6,4))

    sns.histplot(
        df["bmi"],
        bins=20,
        kde=True
    )

    st.pyplot(fig)

# ======================
# Baris 4
# ======================

col1, col2 = st.columns(2)

with col1:

    st.subheader("Average Glucose Level")

    fig, ax = plt.subplots(figsize=(6,4))

    sns.histplot(
        df["avg_glucose_level"],
        bins=20,
        kde=True
    )

    st.pyplot(fig)

with col2:

    st.subheader("Smoking Status")

    fig, ax = plt.subplots(figsize=(6,4))

    sns.countplot(
        data=df,
        x="smoking_status",
        ax=ax
    )

    plt.xticks(rotation=20)

    st.pyplot(fig)
