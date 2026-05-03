import requests
import time
URL = "http://localhost:8000/ingest"
failure_events = [
    {"component": "RDBMS", "severity": "HIGH"},
    {"component": "CACHE_CLUSTER_01", "severity": "CRITICA"},