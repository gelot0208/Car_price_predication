import streamlit as st
import pandas as pd
import pickle
from datetime import datetime

# Function to load the pre-trained model
def load_model():
    try:
        with open('model.pkl', 'rb') as file:
            model = pickle.load(file)
        st.success("Pre-trained model loaded successfully.")
        return model
    except FileNotFoundError:
        st.error("Model file 'model.pkl' not found. Please ensure the pre-trained model is available in the same directory.")
        return None
    except Exception as e:
        st.error(f"Error loading model: {str(e)}")
        return None

# Streamlit app
st.title("Car Price Prediction App")

# Load the model
model = load_model()

if model is not None:
    # User inputs
    st.header("Enter Car Details")
    year = st.number_input("Year of Purchase", min_value=1900, max_value=datetime.now().year, value=2015)
    present_price = st.number_input("Present Price (in lakhs)", min_value=0.0, value=5.0)
    kms_driven = st.number_input("Kms Driven", min_value=0, value=20000)
    owner = st.selectbox("Number of Previous Owners", [0, 1, 2, 3])
    fuel_type = st.selectbox("Fuel Type", ['Petrol', 'Diesel', 'CNG'])
    seller_type = st.selectbox("Seller Type", ['Dealer', 'Individual'])
    transmission = st.selectbox("Transmission", ['Manual', 'Automatic'])

    # Prepare input data
    current_year = datetime.now().year
    age = current_year - year

    # One-hot encoding for inputs (matching the training encoding)
    diesel = 1 if fuel_type == 'Diesel' else 0
    petrol = 1 if fuel_type == 'Petrol' else 0
    individual = 1 if seller_type == 'Individual' else 0
    manual = 1 if transmission == 'Manual' else 0

    input_data = pd.DataFrame({
        'Year': [age],
        'Present_Price': [present_price],
        'Kms_Driven': [kms_driven],
        'Owner': [owner],
        'Diesel': [diesel],
        'Petrol': [petrol],
        'Individual': [individual],
        'Manual': [manual]
    })

    # Predict
    if st.button("Predict Price"):
        prediction = model.predict(input_data)[0]
        st.success(f"The predicted selling price is {prediction:.2f} lakhs.")
