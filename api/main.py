
import joblib
import pandas as pd

from pathlib import Path
from datetime import datetime, timezone

from fastapi import FastAPI
from src.data_generator import SensorGenerator
from api.aleart import send_alert


# Project paths
BASE_DIR = Path(__file__).resolve().parent.parent

MODEL_PATH = BASE_DIR / "models" / "model.joblib"
DATA_PATH = BASE_DIR / "data" / "ai4i2020.csv"

# Sensor features
FEATURES = [
    "Air temperature [K]",
    "Process temperature [K]",
    "Rotational speed [rpm]",
    "Torque [Nm]",
    "Tool wear [min]"
]

THRESHOLD = 0.7

# Initialize application
app = FastAPI(title="Predictive Maintenance API")

# Load trained model
model = joblib.load(MODEL_PATH)

# Load historical dataset
df = pd.read_csv(DATA_PATH)

# Initialize sensor generator
generator = SensorGenerator(df)


@app.get("/")
def home():
    return {
        "message": "Predictive Maintenance API Running"
    }


@app.get("/health")
def health():
    return {
        "status": "healthy"
    }


@app.get("/sensor")
def sensor_stream():

    # Generate sensor readings
    reading = generator.generate()

    # Convert readings into DataFrame
    input_data = pd.DataFrame(
        [reading],
        columns=FEATURES
    )

    # Predict failure probability
    probability = float(
        model.predict_proba(input_data)[0][1]
    )

    # Check alert threshold
    alert = probability >= THRESHOLD

    if alert:
        send_alert(probability, reading)

    return {
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "sensor_readings": reading,
        "failure_probability": probability,
        "alert": alert,
        "status": "WARNING" if alert else "NORMAL"
    }
