from fastapi import FastAPI
import pandas as pd
import joblib
from predictionDataObject import PredictionDataObject

app = FastAPI()

# load the saved model (it is in the main project folder)
model = joblib.load("../model.pkl")


@app.get("/")
def home():
    return {"message": "Laptop price server. Try /laptop?ram=16&weight=1.8&inches=15.6&ssd=512&touch=0"}


@app.get("/laptop")
def laptop(ram: int, weight: float, inches: float, ssd: int, touch: int):
    data = pd.DataFrame({
        "Ram": [ram],
        "Weight": [weight],
        "Inches": [inches],
        "SSD": [ssd],
        "Touchscreen": [touch]
    })

    price = float(model.predict(data)[0])

    # save the request and the prediction in the database
    predictionDataObj = PredictionDataObject()
    predictionDataObj.create(ram, weight, inches, ssd, touch, price)
    predictionDataObj.close()

    return {
        "Ram": ram,
        "Weight": weight,
        "Inches": inches,
        "SSD": ssd,
        "Touchscreen": touch,
        "Predicted Price": round(price, 2)
    }


@app.get("/predictions")
def get_predictions():
    # get all the saved predictions from the database
    predictionDataObj = PredictionDataObject()
    predictions = predictionDataObj.get_all()
    predictionDataObj.close()
    return predictions