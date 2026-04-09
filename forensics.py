import os
import time

def take_snapshot():
    filename = f"snapshots/snapshot_{int(time.time())}.txt"
    with open(filename, "w") as f:
        f.write("System snapshot data")
    print(f"📸 Snapshot saved: {filename}")

def collect_logs():
    filename = f"logs/log_{int(time.time())}.txt"
    with open(filename, "w") as f:
        f.write("Logs collected")
    print(f"📜 Logs saved: {filename}")

def create_investigation_env():
    os.makedirs("investigation/env", exist_ok=True)
    print("🧪 Investigation environment ready")