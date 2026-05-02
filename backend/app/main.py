from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.ingest import router as ingest_router
from app.core.mongo_client import mongo_db
from app.core.metrics import get_metrics

# ✅ Redis
from app.core.redis_client import cache_metrics, get_cached_metrics

app = FastAPI()

# ======================
# 🔗 ROUTERS
# ======================
app.include_router(ingest_router)

# ======================
# 🌐 CORS
# ======================
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ======================
# 📊 METRICS API (CACHED)
# ======================
@app.get("/metrics")
def metrics_api():
    cached = get_cached_metrics()
    if cached:
        return cached

    data = get_metrics(mongo_db)
    cache_metrics(data)
    return data

# ======================
# 📦 RAW SIGNALS (DEBUG)
# ======================
@app.get("/signals")
def get_signals():
    return list(mongo_db.signals.find({}, {"_id": 0}))