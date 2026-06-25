
import streamlit as st

st.title("ℹ️ About")

st.markdown("""
## Stroke Prediction Dashboard

Dashboard ini merupakan implementasi model **Machine Learning**
untuk memprediksi risiko stroke menggunakan algoritma
**Gaussian Naïve Bayes**.

---

### 🎯 Tujuan Penelitian

Membangun model klasifikasi yang mampu memprediksi
kemungkinan seseorang mengalami stroke berdasarkan
karakteristik pasien.

---

### 🤖 Algoritma

Model yang digunakan adalah:

**Gaussian Naïve Bayes**

Algoritma ini dipilih karena:

- Mudah diimplementasikan
- Cepat dalam proses training
- Cocok untuk klasifikasi
- Memiliki performa yang baik pada dataset penelitian

---

### 📊 Dataset

Dataset yang digunakan berisi informasi pasien seperti:

- Gender
- Age
- Hypertension
- Heart Disease
- Ever Married
- Work Type
- Residence Type
- Average Glucose Level
- BMI
- Smoking Status

Target klasifikasi:

- Stroke
- Tidak Stroke

---

### 👨‍💻 Dibuat Oleh

Mahasiswa Program Studi Sistem Informasi

Sebagai implementasi penelitian Data Mining
menggunakan algoritma Gaussian Naïve Bayes.
""")
