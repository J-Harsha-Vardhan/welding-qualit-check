import streamlit as st
import pandas as pd
import joblib

# Title of the app
st.title("🔧 IIoT Welding Quality Prediction System")

# Load the trained model
model = joblib.load("weld_quality_model.pkl")

# Input fields for user
st.subheader("Enter Sensor Readings:")
voltage = st.number_input("Voltage (V):", min_value=0.0, max_value=60.0, value=10.0)
current = st.number_input("Current (A):", min_value=0.0, max_value=30.0, value=5.0)
temperature = st.number_input("Temperature (°C):", min_value=0.0, max_value=100.0, value=24.0)

# Button to predict
if st.button("Predict Weld Quality"):
    # Create a DataFrame from user input
    data = pd.DataFrame([[voltage, current, temperature]], columns=["Voltage", "Current", "Temperature"])
    
    # Make prediction
    prediction = model.predict(data)[0]

    # Show result
    if prediction == 1:
        st.success("✅ Good Weld Quality")
    else:
        st.error("❌ Bad Weld Quality")

# Footer
st.markdown("---")
st.caption(" IIoT Welding Quality Prediction Project")
