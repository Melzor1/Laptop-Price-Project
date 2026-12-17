from fastapi import FastAPI
import pandas as pd
import joblib

app = FastAPI()

# load the saved model
model = joblib.load("model.pkl")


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

    price = model.predict(data)[0]

    return {
        "Ram": ram,
        "Weight": weight,
        "Inches": inches,
        "SSD": ssd,
        "Touchscreen": touch,
        "Predicted Price": round(price, 2)
    }
