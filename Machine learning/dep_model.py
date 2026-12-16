from fastapi import FastAPI
from pydantic import BaseModel
import pandas as pd
import pickle
import numpy as np

# Load pickled model, scaler, and encoders
with open('customer_churn_model_1.pkl', 'rb') as f:
    loaded_model = pickle.load(f)

with open('encoders.pkl', 'rb') as f:
    encoders = pickle.load(f)

with open('scaler.pkl', 'rb') as f:
    scaler = pickle.load(f)

# Initialize FastAPI app
app = FastAPI(title="Customer Churn Prediction API")

# Define expected input schema using Pydantic
class PredictionRequest(BaseModel):
    gender: str
    SeniorCitizen: int
    Partner: str
    Dependents: str
    tenure: int
    PhoneService: str
    MultipleLines: str
    InternetService: str
    OnlineSecurity: str
    OnlineBackup: str
    DeviceProtection: str
    TechSupport: str
    StreamingTV: str
    StreamingMovies: str
    Contract: str
    PaperlessBilling: str
    PaymentMethod: str
    MonthlyCharges: float
    TotalCharges: float

# Prediction logic
def make_prediction(input_data: dict):
    # Convert input dict to DataFrame
    input_df = pd.DataFrame([input_data])

    # Apply encoders to categorical columns
    for col, encoder in encoders.items():
        if col in input_df.columns:
            input_df[col] = encoder.transform(input_df[col])

    # Convert TotalCharges to numeric (in case of bad values)
    input_df['TotalCharges'] = pd.to_numeric(input_df['TotalCharges'], errors='coerce').fillna(0)

    # Scale numerical columns
    numerical_cols = ['tenure', 'MonthlyCharges', 'TotalCharges']
    input_df[numerical_cols] = scaler.transform(input_df[numerical_cols])

    # Make prediction
    prediction = loaded_model.predict(input_df)[0]
    probability = loaded_model.predict_proba(input_df)[0, 1]

    return "Churn" if prediction == 1 else "No Churn", round(float(probability), 4)

# POST endpoint to make predictions
@app.post("/predict")
async def predict(data: PredictionRequest):
    input_data = data.dict()
    prediction, probability = make_prediction(input_data)
    return {
        "prediction": prediction,
        "churn_probability": probability
    }

# Health check
@app.get("/")
def read_root():
    return {"message": "Customer Churn Prediction API is running."}
