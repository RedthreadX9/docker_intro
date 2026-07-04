import time
import random
import os

os.makedirs("/app/shared_data", exist_ok=True)
log_file_path = "/app/shared_data/sensor_readings.txt"

print("Sensor simulator starting...")
while True:
    reading = random.uniform(10.0, 100.0)
    with open(log_file_path, "a") as f:
        f.write(f"Timestamp: {time.time()} | Reading: {reading:.2f}\n")
    time.sleep(2)
