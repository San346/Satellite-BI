import rasterio
import numpy as np

with rasterio.open("scripts/ndvi_images/merged_ndvi.tif") as src:
    ndvi = src.read(1)
    print("Min NDVI:", np.min(ndvi))
    print("Max NDVI:", np.max(ndvi))
    print("Mean NDVI:", np.mean(ndvi))
