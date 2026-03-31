import numpy as np
import matplotlib.pyplot as plt
from tensorflow.keras.models import load_model

# Load data
X = np.load("data/X.npy")
y = np.load("data/y.npy")

# Load model
model = load_model("models/lstm_model.h5", compile=False)

# Predict
predictions = model.predict(X)

# Error
errors = np.mean((predictions - y) ** 2, axis=1)

# Threshold
threshold = np.mean(errors) + 2 * np.std(errors)

# Plot
plt.figure()
plt.plot(errors, label="Error")
plt.axhline(y=threshold, linestyle="--", label="Threshold")

plt.title("Anomaly Detection")
plt.xlabel("Time")
plt.ylabel("Error")
plt.legend()

plt.savefig("results/anomaly_plot.png")
print("Plot saved as results/anomaly_plot.png")
