import os
import rasterio
import numpy as np
import matplotlib.pyplot as plt

# Folder containing your NDVI .tif files
folder = r"C:\Users\sanrenran\OneDrive\satellite-bi\scripts\ndvi_images"

# Define months in order
months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun",
          "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]

avg_values = []

for month in months:
    file_name = f"NDVI_{month}2025.tif"
    file_path = os.path.join(folder, file_name)
    if os.path.exists(file_path):
        with rasterio.open(file_path) as src:
            ndvi = src.read(1)
            ndvi = np.where(np.isnan(ndvi), 0, ndvi)  # Handle NaN values
            avg_ndvi = np.mean(ndvi)
            avg_values.append(avg_ndvi)
            print(f"{month}: Avg NDVI = {avg_ndvi:.3f}")
    else:
        avg_values.append(None)
        print(f"{month}: File not found!")

# --- Plotting NDVI Trend ---
plt.figure(figsize=(10, 5))
plt.plot(months, avg_values, marker='o', linestyle='-', linewidth=2)
plt.title("NDVI Trend (Jan–Dec 2025)")
plt.xlabel("Month")
plt.ylabel("Average NDVI")
plt.grid(True)
plt.show()
