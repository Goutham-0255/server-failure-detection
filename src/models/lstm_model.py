import numpy as np
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import LSTM, Dense, Reshape

# Load data
X = np.load("data/X.npy")
y = np.load("data/y.npy")

# Build model
model = Sequential([
    LSTM(64, input_shape=(X.shape[1], X.shape[2])),
    Dense(64, activation='relu'),
    Dense(5 * 2),   # 5 future steps * 2 features
    Reshape((5, 2))
])

model.compile(optimizer='adam', loss='mse')

# Train
model.fit(X, y, epochs=10, batch_size=16)

# Save
model.save("models/lstm_model.h5")

print("Model trained for future prediction!")
