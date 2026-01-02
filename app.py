import streamlit as st
import pickle
import numpy as np

# Load trained model
model = pickle.load(open("sales_model.pkl", "rb"))

st.title("📈 Sales Forecasting App (Random Forest)")

st.write("Enter required inputs to predict sales")

# User inputs
lag_1 = st.number_input("Sales Yesterday (lag_1)", min_value=0.0)
lag_7 = st.number_input("Sales 7 Days Ago (lag_7)", min_value=0.0)
lag_14 = st.number_input("Sales 14 Days Ago (lag_14)")
roll_7 = st.number_input("Last 7 Days Avg Sales (roll_7)")
roll_14 = st.number_input("Last 14 Days Avg Sales (roll_14)")
dayofweek = st.number_input("Day of Week (0=Mon, 6=Sun)", min_value=0, max_value=6)
month = st.number_input("Month (1–12)", min_value=1, max_value=12)
weekofyear = st.number_input("Week of Year (1–52)", min_value=1, max_value=52)
is_holiday = st.selectbox("Is it a holiday?", [0, 1])

# Predict button
if st.button("Predict Sales"):
    input_data = np.array([[ 
        lag_1, lag_7, lag_14,
        roll_7, roll_14,
        dayofweek, month, weekofyear,
        is_holiday
    ]])
    
    prediction = model.predict(input_data)[0]
    st.success(f"Predicted Sales: {round(prediction, 2)}")
