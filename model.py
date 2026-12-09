import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import LSTM, Dense

df = pd.read_csv("preprocessed.csv")
data = df["moisture_norm"].values.reshape(-1, 1)

look_back = 5

def create_sequence(dataset, look_back):
    X, y = [], []
    for i in range(look_back, len(dataset)):
        X.append(dataset[i-look_back:i, 0])
        y.append(dataset[i, 0])
    return np.array(X), np.array(y)

X_seq, y_seq = create_sequence(data, look_back)
X_lstm = X_seq.reshape(X_seq.shape[0], X_seq.shape[1], 1)

X_lr = np.arange(len(data)).reshape(-1, 1)
lr = LinearRegression()
lr.fit(X_lr, data)

model = Sequential()
model.add(LSTM(32, input_shape=(look_back, 1)))
model.add(Dense(1))
model.compile(loss="mse", optimizer="adam")
model.fit(X_lstm, y_seq, epochs=20, batch_size=4, verbose=1)

future_steps = 24
future_index = np.arange(len(data), len(data) + future_steps).reshape(-1, 1)
lr_future = lr.predict(future_index)

last_input = X_lstm[-1:].copy()
lstm_future = []

for _ in range(future_steps):
    pred = model.predict(last_input, verbose=0)
    lstm_future.append(pred[0, 0])
    last_input = np.roll(last_input, -1, axis=1)
    last_input[0, -1, 0] = pred

plt.figure(figsize=(13, 6))
plt.plot(np.arange(len(data)), data, label="Historical")
plt.plot(future_index, lr_future, label="Linear Regression")
plt.plot(future_index, lstm_future, label="LSTM")
plt.title("12‑hour Soil Moisture Forecast")
plt.legend()
plt.tight_layout()
plt.savefig("prediction_result.png")

print("Saved prediction_result.png")
