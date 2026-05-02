from datetime import datetime
from fastapi import APIRouter, Request
from app.core.mongo_client import mongo_db

router = APIRouter()

@router.post("/ingest")
async def ingest_signal(request: Request):
    signal = await request.json()
    signal["timestamp"] = datetime.utcnow()
    mongo_db.signals.insert_one(signal)
    print(f"Inserted:", signal)


    return {"status": "ok"}