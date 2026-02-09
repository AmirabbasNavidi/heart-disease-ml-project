import streamlit as st
import pandas as pd
import joblib

# Load trained model
model = joblib.load("heart_model.pkl")


st.title("❤️ Heart Disease Prediction App")

st.write("Enter patient information:")

age = st.slider("Age", 20, 80, 50)
sex = st.selectbox("Sex (0 = Male, 1 = Female)", [0, 1])
dataset = st.selectbox("Dataset (1=Cleveland,2=Hungarian,3=VA Long Beach,4=Switzerland)", [1, 2, 3, 4])
cp = st.selectbox("Chest Pain Type (0-3)", [0, 1, 2, 3])
trestbps = st.number_input("Resting Blood Pressure", 80, 200, 120)
chol = st.number_input("Cholesterol", 100, 400, 200)
fbs = st.selectbox("Fasting Blood Sugar (>120 mg/dl)",[0,1])
restecg = st.selectbox("Resting ECG (0,1,2)", [0, 1, 2])
thalch = st.number_input("Max Heart Rate Achieved", 70, 220, 150)
exang = st.selectbox("Exercise Induced Angina (0=No,1=Yes)", [0, 1])
oldpeak = st.number_input("ST Depression induced by exercise", 0.0, 10.0, 1.0)
slope = st.selectbox("Slope of peak exercise ST segment (0-2)", [0, 1, 2])
ca = st.selectbox("Number of major vessels (0-3)", [0, 1, 2, 3])
thal = st.selectbox("Thalassemia (0=normal,1=fixed defect,2=reversable defect)", [0, 1, 2])

if st.button("Predict"):
    
    sex = int(sex)
    dataset = int(dataset)
    cp = int(cp)
    fbs = int(fbs)
    restecg = int(restecg)
    exang = int(exang)
    slope = int(slope)
    ca = float(ca)
    thal = int(thal)
    oldpeak = float(oldpeak)
    thalch = float(thalch)
    trestbps = float(trestbps)
    chol = float(chol)

    if chol > 300:
        st.warning("High cholesterol detected!")

    
    new_patient = pd.DataFrame({
        "age":[age],
        "sex":[sex],
        "dataset":[dataset],
        "cp":[cp],
        "trestbps":[trestbps],
        "chol":[chol],
        "fbs":[fbs],
        "restecg":[restecg],
        "thalch":[thalch],
        "exang":[exang],
        "oldpeak":[oldpeak],
        "slope":[slope],
        "ca":[ca],
        "thal":[thal]
    })

    labels = {
        0: 'No Heart Disease',
        1: 'Mild',
        2: 'Moderate',
        3: 'Severe',
        4: 'Very Severe'
    }

    prediction = model.predict(new_patient)

    st.success(f"Prediction: {labels[prediction[0]]}")


