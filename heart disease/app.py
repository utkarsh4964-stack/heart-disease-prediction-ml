import streamlit as st
import pickle
import numpy as np

# Load model
model = pickle.load(open("heart_model.pkl", "rb"))

st.title("Heart Disease Prediction")

age = st.number_input("Age")
sex = st.number_input("Sex (1=Male, 0=Female)")
cp = st.number_input("Chest Pain Type")
trestbps = st.number_input("Resting Blood Pressure")
chol = st.number_input("Cholesterol")
fbs = st.number_input("Fasting Blood Sugar")
restecg = st.number_input("Rest ECG")
thalach = st.number_input("Max Heart Rate")
exang = st.number_input("Exercise Induced Angina")
oldpeak = st.number_input("Oldpeak")
slope = st.number_input("Slope")
ca = st.number_input("Number of Vessels")
thal = st.number_input("Thal")

if st.button("Predict"):

    data = np.array([[age,sex,cp,trestbps,chol,fbs,
                      restecg,thalach,exang,oldpeak,
                      slope,ca,thal]])

    prediction = model.predict(data)

    if prediction[0] == 1:
        st.error("Heart Disease Detected")
    else:
        st.success("No Heart Disease")