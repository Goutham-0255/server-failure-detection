import numpy as np
from tensorflow.keras.models import load_model

# Load model
model = load_model("models/lstm_model.h5", compile=False)

# Load data
X = np.load("data/X.npy")
y = np.load("data/y.npy")

# Predict
predictions = model.predict(X)

# Calculate error
errors = np.mean((predictions - y) ** 2, axis=1)

# Threshold (simple)
threshold = np.mean(errors) + 2 * np.std(errors)

# Detect anomalies
anomalies = errors > threshold

print("Total samples:", len(errors))
print("Anomalies detected:", np.sum(anomalies))
