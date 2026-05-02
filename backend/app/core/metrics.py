from datetime import datetime, timedelta

def get_metrics(mongo_db):
    now = datetime.utcnow()
    last_minute = now - timedelta(seconds=60)

    # Total signals
    total = mongo_db.signals.count_documents({})

    # Recent signals (last 60 sec)
    recent = mongo_db.signals.count_documents({
        "timestamp": {"$gte": last_minute}
    })

    signals_per_sec = round(recent / 10, 2)

    # Component aggregation
    components = list(
        mongo_db.signals.aggregate([
            {
                "$group": {
                    "_id": "$component_id",
                    "count": {"$sum": 1},
                    "max_severity": {"$max": "$severity"}
                }
            }
        ])
    )

    # 🔥 Alerts logic
    alerts = []
    for comp in components:
        if comp["count"] > 1000:
            alerts.append(f"⚠️ High load on {comp['_id']}")

        if comp.get("max_severity") == "HIGH":
            alerts.append(f"🔥 Critical issue in {comp['_id']}")

    return {
        "total_signals": total,
        "signals_per_sec": signals_per_sec,
        "components": components,
        "alerts": alerts
    }