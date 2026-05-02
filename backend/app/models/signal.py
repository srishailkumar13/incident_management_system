from pydantic import BaseModel
from datetime import datetime

class Signal(BaseModel):
    component_id: str
    severity: str
    message: str
    timestamp: datetime