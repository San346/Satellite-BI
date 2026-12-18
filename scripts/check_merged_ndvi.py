import rasterio

# Path to your merged raster
merged_raster_path = r"C:\Users\sanrenran\OneDrive\satellite-bi\scripts\ndvi_images\merged_ndvi.tif"

# Open the raster
with rasterio.open(merged_raster_path) as src:
    ndvi_data = src.read(1)  # Read the first band
    print(f"Raster shape (rows, cols): {ndvi_data.shape}")
    print(f"Raster CRS: {src.crs}")
    print(f"Raster bounds: {src.bounds}")
