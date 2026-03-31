import pandas as pd
import numpy as np

data = []

# Normal region
for i in range(200):
    cpu = np.random.uniform(5, 15)
    mem = np.random.uniform(40, 60)
    data.append([cpu, mem])

# Gradual increase
for i in range(100):
    cpu = 15 + i * 0.5 + np.random.uniform(-2, 2)
    mem = 60 + i * 0.2 + np.random.uniform(-3, 3)
    data.append([cpu, mem])

# High spike
for i in range(50):
    cpu = np.random.uniform(80, 95)
    mem = np.random.uniform(80, 95)
    data.append([cpu, mem])

# Cool down
for i in range(100):
    cpu = 90 - i * 0.7 + np.random.uniform(-2, 2)
    mem = 85 - i * 0.5 + np.random.uniform(-3, 3)
    data.append([cpu, mem])

df = pd.DataFrame(data, columns=["cpu_usage", "memory_usage"])
df.to_csv("data/metrics.csv", index=False)

print("✅ Synthetic dataset created!")
