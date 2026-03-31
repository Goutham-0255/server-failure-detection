import time
import requests
import csv
from datetime import datetime
import os

PROMETHEUS_URL = "http://localhost:9090"


OUTPUT_FILE = "data/metrics.csv"

# Create file if not exists
if not os.path.exists(OUTPUT_FILE):
    os.makedirs("data", exist_ok=True)
    with open(OUTPUT_FILE, mode='w', newline='') as file:
        writer = csv.writer(file)
        writer.writerow(["timestamp", "cpu_usage", "memory_usage"])


def get_cpu_usage():
    query = '(1 - avg(rate(node_cpu_seconds_total{mode="idle"}[30s]))) * 100'

    response = requests.get(
        f"{PROMETHEUS_URL}/api/v1/query",
        params={"query": query}
    )

    data = response.json()

    if data['data']['result']:
        cpu = float(data['data']['result'][0]['value'][1])
        return cpu
    else:
        return 0


def get_memory_usage():
    query = '(1 - (node_memory_MemAvailable_bytes / node_memory_MemTotal_bytes)) * 100'

    response = requests.get(
        f"{PROMETHEUS_URL}/api/v1/query",
        params={"query": query}
    )

    data = response.json()

    if data['data']['result']:
        memory = float(data['data']['result'][0]['value'][1])
        return memory
    else:
        return 0


def main():
    print("Starting continuous data collection...\n")

    while True:
        cpu = get_cpu_usage()
        memory = get_memory_usage()

        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        print(f"[{timestamp}] CPU: {cpu:.2f}% | Memory: {memory:.2f}%")

        with open(OUTPUT_FILE, mode='a', newline='') as file:
            writer = csv.writer(file)
            writer.writerow([timestamp, cpu, memory])

        time.sleep(10)  # collect every 60 seconds


if __name__ == "__main__":
    main()
