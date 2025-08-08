# main.py 
from fastapi import FastAPI
from pydantic import BaseModel 
from model import model # from your model.py
import uvicorn 

app = FastAPI()
# app is the object of fastapi class

class InputData(BaseModel):
    feature1 : float 
    # Add more features as needed 

@app.get('/')
def index():
    return{'message':'hello world'}

@app.post("/predict")
def predict(data: InputData):
    input_features = [[data.feature1]]
    prediction = model.predict(input_features)
    return {"prediction": prediction[0]}
