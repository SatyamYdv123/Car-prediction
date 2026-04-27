
import streamlit as st
import pandas as pd
import joblib

# Load model
LRmodel = joblib.load("LineraRegressionModel.pkl")

# Load dataset
data = pd.read_csv("clean_car.csv")

# Unique values
companies = data['company'].unique()
names = data['name'].unique()

# Page config
st.set_page_config(page_title="Car Price Prediction", layout="centered")

# Title
st.title("🚗 Car Price Prediction App")

# ---------------- INPUT FIELDS ---------------- #

# Company
selected_company = st.selectbox("Select Car Company", companies)

# Filter models based on company
filtered_models = [i for i in names if selected_company in i]
selected_model = st.selectbox("Select Car Model", filtered_models)

# Fuel type
fuel_type = st.selectbox("Select Fuel Type", ["Petrol", "Diesel"])

# Year
year = st.number_input("Year of Purchase", min_value=1990, max_value=2025, step=1)

# KMs driven
kms_driven = st.number_input("Kilometers Driven", min_value=0, step=100)

# ---------------- PREDICTION ---------------- #

if st.button("Predict Price"):

    # Create input dataframe (IMPORTANT FIX)
    input_df = pd.DataFrame({
        'name': [selected_model],
        'company': [selected_company],
        'year': [int(year)],
        'kms_driven': [int(kms_driven)],
        'fuel_type': [fuel_type]
    })

    try:
        prediction = LRmodel.predict(input_df)[0]
        st.success(f"💰 Estimated Price: ₹ {int(prediction):,}")

    except Exception as e:
        st.error(f"Error: {e}")

