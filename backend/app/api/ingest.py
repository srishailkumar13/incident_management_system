
import signal

from fastapi import APIRouter
from pydantic import BaseModel

class Signal(BaseModel):
    component: str
    severity: str

router = APIRouter()

@router.post("/ingest")
async def ingest_signal(signal: Signal):
    component = signal.component
    severity = signal.severity

    print(f"Received: {component} - {severity}")


    return {"status": "ok"}