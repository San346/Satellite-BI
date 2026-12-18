import os
import rasterio
from rasterio.merge import merge
from tqdm import tqdm
from glob import glob

tiles_folder = r"C:\Users\sanrenran\OneDrive\satellite-bi\scripts\ndvi_images"

# Recursively find all .tif files
tile_files = glob(os.path.join(tiles_folder, '**', '*.tif'), recursive=True)
print(f"Total tiles found: {len(tile_files)}")

src_files_to_mosaic = []
for tile in tqdm(tile_files, desc="Opening tiles"):
    src = rasterio.open(tile)
    src_files_to_mosaic.append(src)

mosaic, out_trans = merge(src_files_to_mosaic)
print("Tiles merged successfully!")

out_meta = src_files_to_mosaic[0].meta.copy()
out_meta.update({
    "driver": "GTiff",
    "height": mosaic.shape[1],
    "width": mosaic.shape[2],
    "transform": out_trans
})

output_file = os.path.join(tiles_folder, "merged_ndvi.tif")
with rasterio.open(output_file, "w", **out_meta) as dest:
    dest.write(mosaic)

print(f"✅ Merged NDVI raster saved as: {output_file}")
