from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

# Define what our incoming ML data MUST look like
class InferenceData(BaseModel):
    feature_1: float
    feature_2: float

@app.post("/predict")
def make_prediction(data: InferenceData):
    # Simulate a model calculation
    prediction = (data.feature_1 * 0.5) + (data.feature_2 * 1.2)
    return {"input": data, "predicted_value": prediction}