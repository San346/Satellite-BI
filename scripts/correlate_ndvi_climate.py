import numpy as np
import matplotlib.pyplot as plt

# NDVI averages from your previous analysis (replace with your actual printed values)
avg_ndvi = [0.42, 0.45, 0.50, 0.55, 0.60, 0.58, 0.52, 0.48, 0.46, 0.43, 0.40, 0.38]

# Simulated temperature (°C) and rainfall (mm)
temperature = [24, 26, 29, 32, 34, 33, 31, 30, 29, 27, 25, 24]
rainfall = [12, 18, 25, 40, 80, 120, 150, 130, 90, 50, 20, 10]

months = ["Jan","Feb","Mar","Apr","May","Jun","Jul","Aug","Sep","Oct","Nov","Dec"]

# --- Correlation coefficients ---
corr_temp = np.corrcoef(avg_ndvi, temperature)[0,1]
corr_rain = np.corrcoef(avg_ndvi, rainfall)[0,1]

print(f"🌡️  Correlation between NDVI and Temperature: {corr_temp:.3f}")
print(f"🌧️  Correlation between NDVI and Rainfall: {corr_rain:.3f}")

# --- Plot all trends ---
fig, ax1 = plt.subplots(figsize=(10,5))

ax1.plot(months, avg_ndvi, color='green', marker='o', label='NDVI')
ax1.set_ylabel('NDVI', color='green')
ax1.set_xlabel('Month')
ax1.tick_params(axis='y', labelcolor='green')

ax2 = ax1.twinx()
ax2.plot(months, temperature, color='red', marker='x', label='Temperature (°C)')
ax2.plot(months, rainfall, color='blue', marker='^', label='Rainfall (mm)', linestyle='--')
ax2.set_ylabel('Temperature / Rainfall', color='blue')
ax2.tick_params(axis='y', labelcolor='blue')

plt.title("NDVI vs Temperature and Rainfall (2025)")
fig.tight_layout()
plt.show()
