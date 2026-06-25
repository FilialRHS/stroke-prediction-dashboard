
import streamlit as st
import pandas as pd
import joblib

# ======================
# Load Model
# ======================
model = joblib.load("stroke_model.pkl")

# ======================
# Judul
# ======================
st.title("🤖 Stroke Prediction")

st.write("""
Masukkan data pasien untuk memprediksi apakah pasien
berpotensi mengalami stroke atau tidak.
""")

st.markdown("---")

# ======================
# Input Data
# ======================

col1, col2 = st.columns(2)

with col1:

    gender = st.selectbox(
        "Gender",
        ["Female", "Male", "Other"]
    )

    age = st.number_input(
        "Age",
        min_value=0.0,
        max_value=120.0,
        value=30.0
    )

    hypertension = st.selectbox(
        "Hypertension",
        ["No", "Yes"]
    )

    heart_disease = st.selectbox(
        "Heart Disease",
        ["No", "Yes"]
    )

    ever_married = st.selectbox(
        "Ever Married",
        ["No", "Yes"]
    )

with col2:

    work_type = st.selectbox(
        "Work Type",
        [
            "Govt_job",
            "Never_worked",
            "Private",
            "Self-employed",
            "children"
        ]
    )

    residence = st.selectbox(
        "Residence Type",
        ["Rural", "Urban"]
    )

    avg_glucose = st.number_input(
        "Average Glucose Level",
        value=100.0
    )

    bmi = st.number_input(
        "BMI",
        value=25.0
    )

    smoking = st.selectbox(
        "Smoking Status",
        [
            "Unknown",
            "formerly smoked",
            "never smoked",
            "smokes"
        ]
    )

# ======================
# Mapping Encoding
# ======================

gender_map = {
    "Female": 0,
    "Male": 1,
    "Other": 2
}

married_map = {
    "No": 0,
    "Yes": 1
}

work_map = {
    "Govt_job": 0,
    "Never_worked": 1,
    "Private": 2,
    "Self-employed": 3,
    "children": 4
}

residence_map = {
    "Rural": 0,
    "Urban": 1
}

smoking_map = {
    "Unknown": 0,
    "formerly smoked": 1,
    "never smoked": 2,
    "smokes": 3
}

hyper_map = {
    "No": 0,
    "Yes": 1
}

heart_map = {
    "No": 0,
    "Yes": 1
}

# ======================
# Prediksi
# ======================

st.markdown("---")

if st.button("🔍 Predict", use_container_width=True):

    input_data = pd.DataFrame([{
        "gender": gender_map[gender],
        "age": age,
        "hypertension": hyper_map[hypertension],
        "heart_disease": heart_map[heart_disease],
        "ever_married": married_map[ever_married],
        "work_type": work_map[work_type],
        "Residence_type": residence_map[residence],
        "avg_glucose_level": avg_glucose,
        "bmi": bmi,
        "smoking_status": smoking_map[smoking]
    }])

    prediction = model.predict(input_data)

    st.markdown("---")

    if prediction[0] == 1:

        st.error("## ⚠️ Hasil Prediksi: Berisiko Stroke")

    else:

        st.success("## ✅ Hasil Prediksi: Tidak Berisiko Stroke")

    st.subheader("Data Input")

    st.dataframe(input_data, use_container_width=True)
