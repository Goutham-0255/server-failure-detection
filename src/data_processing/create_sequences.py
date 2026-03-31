import pandas as pd
import numpy as np


def create_sequences(data, sequence_length=10, future_steps=5):
    X = []
    y = []

    for i in range(len(data) - sequence_length - future_steps):
        X.append(data[i:i+sequence_length])
        y.append(data[i+sequence_length:i+sequence_length+future_steps])

    return np.array(X), np.array(y)


if __name__ == "__main__":
    # Load your dataset
    df = pd.read_csv("data/metrics.csv")

    # Use only CPU + Memory
    data = df[['cpu_usage', 'memory_usage']].values

    X, y = create_sequences(data, sequence_length=10, future_steps=5)

    print("X shape:", X.shape)
    print("y shape:", y.shape)

    np.save("data/X.npy", X)
    np.save("data/y.npy", y)
