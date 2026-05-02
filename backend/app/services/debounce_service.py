import time
import threading
signal_batches = {}
last_seen = {}
DEBOUNCE_WINDOW = 5  # seconds
lock = threading.Lock()
def handle_signal(signal):
    component_id = signal["component_id"]
    with lock:
        if component_id not in signal_batches:
            signal_batches[component_id] = []
        signal_batches[component_id].append(signal)
        last_seen[component_id] = time.time()
    print(f"[DEBOUNCE] Added to batch: {component_id}")
    return False
def process_batch(component_id):
    with lock:
        signals = signal_batches.get(component_id, [])
        if not signals:
           return
        print(f"\n [WORK_ITEM CREATED] for {component_id}")
        print(f"Total signals: {len(signals)}")
        severities = [s["severity"] for s in signals]
        print(f"Severities: {severities}")
        signal_batches.pop(component_id, None)
        last_seen.pop(component_id, None)
def debounce_watcher():
    while True:
        time.sleep(1)
        current_time = time.time()
        for component_id in list(last_seen.keys()):
            if current_time - last_seen[component_id] > DEBOUNCE_WINDOW:
                print(f"\n [DEBOUNCE WINDOW EXPIRED] for {component_id}")
                process_batch(component_id)
def start_debounce():
    thread = threading.Thread(target=debounce_watcher, daemon=True)
    thread.start()
    print(f"[DEBOUNCE] Service started ...")
