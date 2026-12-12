from fastapi import FastAPI
from pydantic import BaseModel
import joblib
import pandas as pd

app = FastAPI(title="Decision Tree Regression API")

model = joblib.load("model.pkl")


class InputData(BaseModel):
    Level: float


@app.get("/")
def home():
    return {"message": "Decision Tree Regression API is Running"}


@app.post("/predict")
def predict(data: InputData):
    df = pd.DataFrame([[data.Level]], columns=["Level"])
    prediction = model.predict(df)[0]

    return {
        "Predicted Salary": float(prediction)
    }