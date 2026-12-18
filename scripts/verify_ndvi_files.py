import os
import rasterio
import numpy as np

# Path to folder that has all .tif NDVI images
ndvi_dir = r"C:\Users\sanrenran\OneDrive\satellite-bi\scripts\ndvi_images"

print("🔍 Checking NDVI files in:", ndvi_dir)
files = [f for f in os.listdir(ndvi_dir) if f.endswith(".tif")]
print(f"🗂 Found {len(files)} NDVI files:\n", files, "\n")

# Open each NDVI file and print summary info
for file in files:
    file_path = os.path.join(ndvi_dir, file)
    with rasterio.open(file_path) as src:
        data = src.read(1)  # read first (and only) band
        print(f"📂 {file}: shape={data.shape}, dtype={data.dtype}, min={data.min():.3f}, max={data.max():.3f}")

print("\n✅ All NDVI files verified successfully!")
