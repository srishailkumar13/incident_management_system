import redis
import json

redis_client = redis.Redis(
    host="localhost",
    port=6379,
    decode_responses=True
    
)
def cache_metrics(data):   
    redis_client.set("metrics", json.dumps(data), ex=2)
def get_cached_metrics():
    data = redis_client.get("metrics")
    if data:
        return json.loads(data)
    return None
    # cache for 30 sec