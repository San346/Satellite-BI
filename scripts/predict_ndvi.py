import pandas as pd
import numpy as np
from sklearn.linear_model import LinearRegression
import matplotlib.pyplot as plt

# --- Sample Data (2025) ---
months = np.arange(1, 13)
avg_ndvi = [0.42, 0.45, 0.50, 0.55, 0.60, 0.58, 0.52, 0.48, 0.46, 0.43, 0.40, 0.38]
temperature = [24, 26, 29, 32, 34, 33, 31, 30, 29, 27, 25, 24]
rainfall = [12, 18, 25, 40, 80, 120, 150, 130, 90, 50, 20, 10]

# --- Create DataFrame ---
df = pd.DataFrame({
    "Month": months,
    "Temperature": temperature,
    "Rainfall": rainfall,
    "NDVI": avg_ndvi
})

# --- Train simple regression model ---
X = df[["Temperature", "Rainfall"]]
y = df["NDVI"]

model = LinearRegression()
model.fit(X, y)

# --- Predict for next year's (2026) climate ---
future_temp = [25, 27, 30, 33, 35, 34, 32, 31, 30, 28, 26, 25]
future_rain = [15, 22, 30, 45, 90, 130, 155, 135, 95, 55, 25, 15]

future_df = pd.DataFrame({
    "Month": np.arange(1, 13),
    "Temperature": future_temp,
    "Rainfall": future_rain
})

future_df["Predicted_NDVI"] = model.predict(future_df[["Temperature", "Rainfall"]])

# --- Visualize ---
plt.figure(figsize=(10,5))
plt.plot(df["Month"], df["NDVI"], 'go-', label="Actual NDVI 2025")
plt.plot(future_df["Month"], future_df["Predicted_NDVI"], 'r*-', label="Predicted NDVI 2026")
plt.xlabel("Month")
plt.ylabel("NDVI")
plt.title("🌿 NDVI Prediction for 2026 based on Temperature & Rainfall")
plt.legend()
plt.grid(True)
plt.show()

print(future_df)
