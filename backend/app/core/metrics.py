from datetime import datetime, timedelta
from pymongo import MongoClient

# Mongo connection
client = MongoClient("mongodb://localhost:27017")
db = client["signals_db"]
collection = db["signals"]

def get_metrics():
    try:
        now = datetime.utcnow()
        last_10_sec = now - timedelta(seconds=10)

        # total signals
        total_signals = collection.count_documents({})

        # signals in last 10 seconds
        recent_signals = collection.count_documents({
            "timestamp": {"$gte": last_10_sec}
        })

        # signals per second
        signals_per_sec = recent_signals / 10

        # component aggregation
        components = list(collection.aggregate([
            {
                "$group": {
                    "_id": "$component",
                    "count": {"$sum": 1},
                    "max_severity": {"$max": "$severity"}
                }
            }
        ]))

        return {
            "signals_per_sec": round(signals_per_sec, 2),
            "total_signals": total_signals,
            "components": components,
            "alerts": []
        }

    except Exception as e:
        print("ERROR in get_metrics:", e)
        return {
            "signals_per_sec": 0,
            "total_signals": 0,
            "components": [],
            "alerts": []
        }