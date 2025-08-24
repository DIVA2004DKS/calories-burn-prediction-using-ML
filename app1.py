import streamlit as st
import numpy as np
import joblib

# Load the trained model
model = joblib.load('calories_model.pkl')

# Title
st.title("Calories Burnt Prediction App")

# Input fields
gender = st.selectbox("Gender", options=["male", "female"])
age = st.number_input("Age", min_value=1, max_value=100, step=1)
height = st.number_input("Height (cm)", min_value=50.0, max_value=250.0)
weight = st.number_input("Weight (kg)", min_value=20.0, max_value=200.0)
duration = st.number_input("Exercise Duration (minutes)", min_value=1.0)
heart_rate = st.number_input("Heart Rate", min_value=40.0, max_value=220.0)
body_temp = st.number_input("Body Temperature (°C)", min_value=30.0, max_value=45.0)

# Preprocess gender
gender_encoded = 0 if gender == "male" else 1

# Prediction
if st.button("Predict Calories Burnt"):
    input_data = np.array([[gender_encoded, age, height, weight, duration, heart_rate, body_temp]])
    prediction = model.predict(input_data)
    st.success(f"Estimated Calories Burnt: {prediction[0]:.2f}")
