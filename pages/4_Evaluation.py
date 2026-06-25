
import streamlit as st
import pickle
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# ======================
# Load Evaluation
# ======================

with open("evaluation.pkl", "rb") as f:
    evaluation = pickle.load(f)

accuracy = evaluation["accuracy"]
precision = evaluation["precision"]
recall = evaluation["recall"]
f1 = evaluation["f1"]
cm = evaluation["confusion_matrix"]

# ======================
# Judul
# ======================

st.title("📉 Model Evaluation")

st.write("""
Halaman ini menampilkan hasil evaluasi model
Gaussian Naïve Bayes.
""")

st.markdown("---")

# ======================
# Metric
# ======================

col1, col2, col3, col4 = st.columns(4)

col1.metric("Accuracy", f"{accuracy:.2%}")
col2.metric("Precision", f"{precision:.2%}")
col3.metric("Recall", f"{recall:.2%}")
col4.metric("F1-Score", f"{f1:.2%}")

# ======================
# Confusion Matrix
# ======================

st.markdown("---")

st.subheader("Confusion Matrix")

fig, ax = plt.subplots(figsize=(5,4))

sns.heatmap(
    cm,
    annot=True,
    fmt="d",
    cmap="Blues",
    xticklabels=["Tidak Stroke","Stroke"],
    yticklabels=["Tidak Stroke","Stroke"]
)

plt.xlabel("Prediksi")

plt.ylabel("Aktual")

st.pyplot(fig)
