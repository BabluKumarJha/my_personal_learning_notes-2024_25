import torch
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.preprocessing import MinMaxScaler
import pickle
import torch

# with open('C:\\Users\\BKJST\\Desktop\\python\\Project\\Sales forecasting sql server\\sales forecasting\\lstm.pickle', 'rb') as f:
# with open('lstm.pickle', 'rb') as handle:
#     model = pickle.load(handle)
# print(model)

model = torch.load('rnn_model.pth')

device = torch.device('cuda' if torch.cuda.is_available() else 'cpu')
# ---------------------------
# 1. Prepare your data (already grouped by day)
# ---------------------------
# Example: assume df has columns ['date', 'sales']
df = pd.read_csv('train.csv')
daily_sales = df.groupby("date")["sales"].sum().reset_index()
daily_sales = daily_sales.set_index("date")

# ---------------------------
# 2. Scale sales
# ---------------------------
scaler = MinMaxScaler()
sales_scaled = scaler.fit_transform(daily_sales[["sales"]])

# ---------------------------
# 3. Get last look_back window
# ---------------------------
look_back = 30   # same as training
last_seq = sales_scaled[-look_back:]
current_seq = torch.tensor(last_seq, dtype=torch.float32).unsqueeze(0).to(device)  # shape (1, look_back, 1)

# ---------------------------
# 4. Forecast future
# ---------------------------
future_steps = 30   # predict 30 days
model.eval()
predictions_scaled = []

with torch.no_grad():
    for _ in range(future_steps):
        pred = model(current_seq)  # (1,1)
        predictions_scaled.append(pred.item())

        # slide window
        pred_reshaped = pred.view(1, 1, 1)
        current_seq = torch.cat((current_seq[:, 1:, :], pred_reshaped), dim=1)

# ---------------------------
# 5. Inverse scale
# ---------------------------
predictions = scaler.inverse_transform(
    np.array(predictions_scaled).reshape(-1, 1)
)

# ---------------------------
# 6. Build forecast dataframe
# ---------------------------
last_date = daily_sales.index.max()
future_dates = pd.date_range(last_date + pd.Timedelta(days=1), periods=future_steps)

forecast_df = pd.DataFrame({
    "date": future_dates,
    "predicted_sales": predictions.ravel()
}).set_index("date")

print(forecast_df.head())

# ---------------------------
# 7. Plot history + forecast
# ---------------------------
plt.figure(figsize=(12,6))
plt.plot(daily_sales.index, daily_sales["sales"], label="Historical Sales")
plt.plot(forecast_df.index, forecast_df["predicted_sales"], '--', color="red", label="Forecast (30 days)")
plt.axvline(last_date, color="gray", linestyle=":")
plt.xlabel("Date")
plt.ylabel("Sales")
plt.legend()
plt.show()
