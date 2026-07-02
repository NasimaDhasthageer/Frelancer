import streamlit as st
import pickle
import numpy as np

# Load the trained model
with open("income_model.pkl", "rb") as file:
    model = pickle.load(file)

# Title
st.title("💼 Freelancer Income Prediction")
st.write("Enter the freelancer details below to predict monthly income.")

# User Inputs
experience = st.number_input("Years of Experience", min_value=0, max_value=30, value=2)

skills = st.slider("Skill Rating (1-10)", 1, 10, 5)

projects = st.number_input("Number of Completed Projects", min_value=0, max_value=100, value=5)

clients = st.number_input("Number of Clients", min_value=0, max_value=100, value=3)

hours = st.number_input("Working Hours per Week", min_value=1, max_value=100, value=40)

# Prediction
if st.button("Predict Income"):
    input_data = np.array([[experience, skills, projects, clients, hours]])

    prediction = model.predict(input_data)

    st.success(f"💰 Predicted Monthly Income: ₹ {prediction[0]:,.2f}")