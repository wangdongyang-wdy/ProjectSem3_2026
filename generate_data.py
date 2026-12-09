import numpy as np
import pandas as pd
from datetime import datetime, timedelta

np.random.seed(42)

rows = []
start = datetime.now()

for i in range(96):
    t = start + timedelta(minutes=30 * i)
    base = 65 - 0.25 * i
    daily = 4 * np.sin(2 * np.pi * i / 48)
    noise = np.random.normal(0, 1.8)
    moisture = base + daily + noise

    if i in [17, 43, 71]:
        moisture += 12

    moisture = round(np.clip(moisture, 0, 100), 2)
    rows.append([t.strftime("%Y-%m-%d %H:%M:%S"), moisture])

df = pd.DataFrame(rows, columns=["timestamp", "soil_moisture"])
df.to_csv("sim_data.csv", index=False)

print("Done:", len(df), "records")
print(df.head())
