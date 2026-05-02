import time
import random
from datetime import datetime
from app.core.mongo_client import mongo_db

components = ["CACHE_CLUSTER_01", "CACHE_CLUSTER_02", "API_GATEWAY"]

print("[WORKER] Started...")

while True:
    mongo_db.signals.insert_one({
        "component_id": random.choice(components),
        "severity": random.choice(["LOW", "MEDIUM", "HIGH"]),
        "message": "Auto generated signal",
        "timestamp": datetime.utcnow()
    })

    print("Inserted signal")
    time.sleep(1)