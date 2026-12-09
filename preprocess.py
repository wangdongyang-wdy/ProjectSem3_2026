import pandas as pd
import numpy as np
from sklearn.preprocessing import MinMaxScaler
import matplotlib.pyplot as plt

df = pd.read_csv("sim_data.csv")

df["moisture_denoised"] = df["soil_moisture"].rolling(
    window=3, center=True
).mean()
df = df.dropna().reset_index(drop=True)

scaler = MinMaxScaler()
df["moisture_norm"] = scaler.fit_transform(
    df[["moisture_denoised"]]
)

print("Mean:", df["moisture_denoised"].mean())
print("Std:", df["moisture_denoised"].std())
print("Max:", df["moisture_denoised"].max())
print("Min:", df["moisture_denoised"].min())

plt.figure(figsize=(12, 5))
plt.plot(df["timestamp"], df["soil_moisture"],
         label="Raw", alpha=0.4)
plt.plot(df["timestamp"], df["moisture_denoised"],
         label="Denoised", color="red")
plt.xticks(rotation=45)
plt.legend()
plt.tight_layout()
plt.savefig("denoise_plot.png")

df.to_csv("preprocessed.csv", index=False)
print("Saved preprocessed.csv and denoise_plot.png")
