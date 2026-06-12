import pickle
from fastapi import FastAPI
from pydantic import BaseModel
import pandas as pd


with open("simplelr1.bin", "rb") as f:
    model1 = pickle.load(f)

with open("simplelr2.bin", "rb") as f:
    model2 = pickle.load(f)

with open("simplelr3.bin", "rb") as f:
    model3 = pickle.load(f)    

with open("simplelr4.bin", "rb") as f:
    model4 = pickle.load(f)


# def get_prediction() -> float:
#     return 1

class PredictRequest1(BaseModel):
    hours : int

class PredictRequest2(BaseModel):
    hours : int
    schlaf: int

class PredictRequest4(BaseModel):
    statdteil : str
    wohnflaeche : int

app = FastAPI()

@app.get("/")
def useanother():
    return "Please use /docs"

@app.post("/predict_lr1")
def predict_endpoint1(predict_request: PredictRequest1) -> str :

    raw_features = predict_request.model_dump()
    val =  float( raw_features["hours"])
    prediction = model1.predict([[val ]])
    pred = prediction[0]

    return f'entered is ....{val} , pred is {pred}'


@app.post("/predict_lr2")
def predict_endpoint2(predict_request: PredictRequest2) -> str :

    raw_features = predict_request.model_dump()
    val =  float( raw_features["hours"])
    val2 =  float( raw_features["schlaf"])
    prediction = model2.predict([[val , val2]])
    pred = prediction[0]

    return f'entered is ....{val} , pred is {pred}'


@app.post("/predict_lr4")
def predict_endpoint4(predict_request: PredictRequest4) -> str :

    raw_features = predict_request.model_dump()

    val1 =  float( raw_features["wohnflaeche"])
    val2 =   raw_features["statdteil"]

    input = pd.DataFrame({
    "wohnflaeche": [val1],
    "stadtteil": [val2]
    })

    prediction = model4.predict( input )
    pred = prediction[0]

    return f'entered is ....{val1} , {val2}   pred is {pred}'