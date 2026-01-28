from fastapi.middleware.cors import CORSMiddleware
from fastapi import FastAPI
from pydantic import BaseModel
import joblib
from supabase import create_client, Client
import os
from dotenv import load_dotenv

load_dotenv()  # 👈 carga el archivo .env

SUPABASE_URL = os.getenv("SUPABASE_URL")
SUPABASE_KEY = os.getenv("SUPABASE_KEY")

supabase: Client = create_client(SUPABASE_URL, SUPABASE_KEY)

app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # para desarrollo
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MODEL_PATH = os.path.join(BASE_DIR, "..", "modelo", "model.pkl")

model = joblib.load(MODEL_PATH) 

class InputData(BaseModel):
    ph: float
    Hardness: float
    Solids: float
    Chloramines: float
    Sulfate: float
    Conductivity: float
    Organic_carbon: float
    Trihalomethanes: float
    Turbidity: float


@app.post("/predict")
def predict(data: InputData):

    values = [[
        data.ph,
        data.Hardness,
        data.Solids,
        data.Chloramines,
        data.Sulfate,
        data.Conductivity,
        data.Organic_carbon,
        data.Trihalomethanes,
        data.Turbidity
    ]]

    prediction = model.predict(values)[0]

    # Guardar en Supabase
    supabase.table("predictions").insert({
        "ph": data.ph,
        "hardness": data.Hardness,
        "solids": data.Solids,
        "chloramines": data.Chloramines,
        "sulfate": data.Sulfate,
        "conductivity": data.Conductivity,
        "organic_carbon": data.Organic_carbon,
        "trihalomethanes": data.Trihalomethanes,
        "turbidity": data.Turbidity,
        "prediction": int(prediction)
    }).execute()

    return {
        "prediction": int(prediction)
    }
