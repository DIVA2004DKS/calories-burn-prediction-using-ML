import streamlit as st
import numpy as np
import joblib

# Load the trained model
model = joblib.load('calories_model.pkl')

# Title
st.title("🔥 Real-Time Calories Burnt Prediction App")

st.markdown("Enter your workout details below, and get instant calorie burn estimates!")

# Input fields
gender = st.selectbox("Gender", options=["male", "female"])
age = st.slider("Age", min_value=1, max_value=100, value=25)
height = st.slider("Height (cm)", min_value=50.0, max_value=250.0, value=170.0)
weight = st.slider("Weight (kg)", min_value=20.0, max_value=200.0, value=65.0)
duration = st.slider("Exercise Duration (minutes)", min_value=1.0, max_value=180.0, value=30.0)
heart_rate = st.slider("Heart Rate", min_value=40.0, max_value=220.0, value=100.0)
body_temp = st.slider("Body Temperature (°C)", min_value=30.0, max_value=45.0, value=37.0)

# Preprocess gender
gender_encoded = 0 if gender == "male" else 1

# Predict as soon as inputs change
input_data = np.array([[gender_encoded, age, height, weight, duration, heart_rate, body_temp]])
prediction = model.predict(input_data)

# Display prediction
st.subheader("🔍 Estimated Calories Burnt")
st.metric(label="Calories", value=f"{prediction[0]:.2f} kcal")
