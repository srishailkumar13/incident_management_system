from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pymongo import MongoClient
from datetime import datetime

# import your metrics function
from app.core.metrics import get_metrics

# =========================
# APP INIT
# =========================
app = FastAPI()

# =========================
# CORS (IMPORTANT for Streamlit)
# =========================
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# =========================
# DATABASE
# =========================
client = MongoClient("mongodb://localhost:27017")
db = client["signals_db"]
collection = db["signals"]

# =========================
# INGEST API
# =========================
@app.post("/ingest")
def ingest(data: dict):
    try:
        # 🔥 CRITICAL: timestamp for signals/sec calculation
        data["timestamp"] = datetime.utcnow()

        collection.insert_one(data)

        return {"status": "ok"}

    except Exception as e:
        return {"error": str(e)}


# =========================
# METRICS API
# =========================
@app.get("/metrics")
def metrics_api():
    try:
        data = get_metrics()
        return data

    except Exception as e:
        print("ERROR in /metrics:", e)
        return {
            "signals_per_sec": 0,
            "total_signals": 0,
            "components": [],
            "alerts": []
        }


# =========================
# HEALTH CHECK (optional)
# =========================
@app.get("/")
def home():
    return {"message": "Signal Monitoring API running 🚀"}