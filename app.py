import streamlit as st
import pickle
import pandas as pd

# Load
model = pickle.load(open("churn_model.pkl", "rb"))
scaler = pickle.load(open("scaler.pkl", "rb"))
features = pickle.load(open("features.pkl", "rb"))

st.title("Customer Churn Prediction")

# Inputs
tenure = st.slider("Tenure", 0, 72)
monthly = st.number_input("Monthly Charges")
total = st.number_input("Total Charges")

# Predict
if st.button("Predict"):
    
    # Create DataFrame with correct column names
    data = pd.DataFrame([[tenure, monthly, total, 1, 1]], columns=features)
    
    # Scale
    data_scaled = scaler.transform(data)
    
    # Predict
    pred = model.predict(data_scaled)

    if pred[0] == 1:
        st.error("Customer likely to churn ❌")
    else:
        st.success("Customer will stay ✅")
