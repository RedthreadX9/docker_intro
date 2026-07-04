import time
import os

log_file_path = "/app/shared_data/sensor_readings.txt"

print("Logger starting, waiting for shared file...")
while not os.path.exists(log_file_path):
    time.sleep(1)

with open(log_file_path, "r") as f:
    f.seek(0, 2)  # Move to the end of the file
    while True:
        line = f.readline()
        if not line:
            time.sleep(0.5)
            continue
        print(f"[LOGGER] {line.strip()}", flush=True)
