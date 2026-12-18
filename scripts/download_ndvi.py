import ee
import geemap
import os

# Initialize Earth Engine
ee.Initialize(project='satellite-bi')

# Create output folder locally (for metadata/log)
output_folder = "ndvi_tiles"
if not os.path.exists(output_folder):
    os.makedirs(output_folder)

# Define your region: India bounding box
india_bbox = ee.Geometry.Rectangle([68, 6, 98, 36])  # [xmin, ymin, xmax, ymax]

# Tile settings
tile_size_deg = 1.0   # smaller tiles reduce size
export_scale = 100    # 100 meters per pixel (reduces file size)

# Function to create tiles
def create_tiles(bbox, size_deg):
    # Get bounding box coordinates as Python list
    coords = bbox.bounds().coordinates().getInfo()[0]  # [[xmin, ymin], [xmax, ymin], [xmax, ymax], [xmin, ymax]]
    xmin = coords[0][0]
    ymin = coords[0][1]
    xmax = coords[2][0]
    ymax = coords[2][1]

    tiles = []
    x = xmin
    while x < xmax:
        y = ymin
        while y < ymax:
            tile = ee.Geometry.Rectangle([x, y, min(x + size_deg, xmax), min(y + size_deg, ymax)])
            tiles.append(tile)
            y += size_deg
        x += size_deg
    return tiles

# Create tiles
tiles = create_tiles(india_bbox, tile_size_deg)
print(f"Total tiles created: {len(tiles)}")

# Load Sentinel-2 surface reflectance collection
s2 = ee.ImageCollection("COPERNICUS/S2_SR") \
        .filterBounds(india_bbox) \
        .filterDate('2020-05-01', '2020-05-31')

# Compute NDVI
def addNDVI(image):
    ndvi = image.normalizedDifference(['B8', 'B4']).rename('NDVI')
    return image.addBands(ndvi)

ndvi_collection = s2.map(addNDVI)

# Export NDVI tiles to Google Drive
for idx, tile in enumerate(tiles):
    tile_name = f"tile_{idx+1}"
    print(f"✅ Exporting tile {idx+1}/{len(tiles)}: {tile_name}")

    # Take median NDVI over the time period
    median_ndvi = ndvi_collection.select('NDVI').median().clip(tile)

    task = ee.batch.Export.image.toDrive(
        image=median_ndvi,
        description=tile_name,
        folder="ndvi_tiles",  # Google Drive folder
        fileNamePrefix=tile_name,
        scale=export_scale,
        region=tile.getInfo()['coordinates'],
        maxPixels=1e13
    )
    task.start()

print(f"\n✅ All NDVI tiles export tasks started. Check your Google Drive folder 'ndvi_tiles' for results.")
