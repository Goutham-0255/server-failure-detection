import time
import numpy as np
from tensorflow.keras.models import load_model
from data_collection.collect_metrics import get_cpu_usage, get_memory_usage

# Load trained model
model = load_model("models/lstm_model.h5", compile=False)

window = []
THRESHOLD = 70  # CPU danger level

print("🚀 Starting Real-Time Future Prediction System...\n")

while True:
    cpu = get_cpu_usage()
    memory = get_memory_usage()

    # Add new data
    window.append([cpu, memory])

    # Keep only last 10 values
    if len(window) > 10:
        window.pop(0)

    # Start prediction only when window is full
    if len(window) == 10:
        input_data = np.array(window).reshape(1, 10, 2)

        # Predict future (next 5 steps)
        future_pred = model.predict(input_data, verbose=0)[0]

        future_cpu = future_pred[:, 0]  # CPU predictions

        max_future_cpu = np.max(future_cpu)

        print("====================================")
        print(f"Current CPU: {cpu:.2f}% | Memory: {memory:.2f}%\n")

        print("Predicted next 5 steps (CPU):")
        for i, val in enumerate(future_cpu):
            print(f"t+{i+1}: {val:.2f}%")

        if max_future_cpu > THRESHOLD:
            print(f"\n⚠️ WARNING: CPU may reach {max_future_cpu:.2f}% soon")
        else:
            print("\n✅ System Stable")

        print("====================================\n")

    time.sleep(2)
