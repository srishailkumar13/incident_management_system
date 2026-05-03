import requests
import time
import random

URL = "http://127.0.0.1:8000/ingest"

components = ["CACHE_CLUSTER_01", "CACHE_CLUSTER_02", "API_GATEWAY"]
severities = ["LOW", "MEDIUM", "HIGH"]

# 🔥 Simple debounce (not blocking everything)
last_sent = {}

DEBOUNCE_SECONDS = 2   # small delay only

while True:
    component = random.choice(components)
    severity = random.choice(severities)

    key = f"{component}-{severity}"
    now = time.time()

    # ✅ Allow send if not sent recently
    if key not in last_sent or (now - last_sent[key]) > DEBOUNCE_SECONDS:
        payload = {
            "component": component,
            "severity": severity
        }

        try:
            res = requests.post(URL, json=payload)
            if res.status_code == 200:
                print(f"✅ Sent: {component} | {severity}")
                last_sent[key] = now
            else:
                print("❌ Failed:", res.text)

        except Exception as e:
            print("❌ Error:", e)

    else:
        print(f"⏭️ Skipped (debounce): {component}")

    time.sleep(0.5)   # ⚡ IMPORTANT: keep data flowing