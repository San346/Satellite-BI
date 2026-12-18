import rasterio
import matplotlib.pyplot as plt

# Path to merged raster
merged_raster_path = r"C:\Users\sanrenran\OneDrive\satellite-bi\scripts\ndvi_images\merged_ndvi.tif"

# Open the raster
with rasterio.open(merged_raster_path) as src:
    ndvi_data = src.read(1)

# Plot the NDVI raster
plt.figure(figsize=(12, 8))
plt.imshow(ndvi_data, cmap='YlGn', vmin=-1, vmax=1)  # NDVI usually ranges -1 to 1
plt.colorbar(label='NDVI')
plt.title('Merged NDVI Raster')
plt.xlabel('Columns')
plt.ylabel('Rows')
plt.show()
