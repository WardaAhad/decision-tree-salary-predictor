import os
import streamlit as st
import requests

API_URL = os.environ.get("API_URL", "http://127.0.0.1:8000/predict")

st.title("Decision Tree Regression Salary Prediction")

level = st.number_input(
    "Enter Position Level",
    min_value=1.0,
    max_value=10.0,
    step=0.1
)

if st.button("Predict Salary"):
    try:
        response = requests.post(
            API_URL,
            json={"Level": level}
        )

        if response.status_code == 200:
            result = response.json()
            st.success(f"Predicted Salary: {result['Predicted Salary']}")
        else:
            st.error(f"Error: {response.text}")

    except Exception as e:
        st.error(f"Connection Error: {e}")