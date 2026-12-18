import numpy as np
import rasterio

months = ["Jan","Feb","Mar","Apr","May","Jun","Jul","Aug","Sep","Oct","Nov","Dec"]
for m in months:
    data = np.random.rand(100,100)
    with rasterio.open(
        f"ndvi_images/NDVI_{m}2025.tif",
        "w",
        driver="GTiff",
        height=data.shape[0],
        width=data.shape[1],
        count=1,
        dtype=data.dtype
    ) as dst:
        dst.write(data, 1)
print("✅ Dummy NDVI files generated.")
