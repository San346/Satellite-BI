# scripts/export_ndvi_timeseries.py
import ee
import os
from datetime import datetime, timedelta

ee.Initialize(project='satellite-bi')

# Parameters - adjust as needed
start_year = 2019
end_year = 2025
month_interval = 1  # 1 = monthly
region = ee.Geometry.Rectangle([67, 6, 98, 36])  # India bbox - adjust if you want full country
drive_folder = "ndvi_timeseries"  # folder name in Google Drive
scale = 100  # meters per pixel, use 10 for full resolution (bigger files)

def export_month(year, month, desc):
    start = ee.Date.fromYMD(year, month, 1)
    end = start.advance(month_interval, 'month')
    collection = (ee.ImageCollection('COPERNICUS/S2_HARMONIZED')
                  .filterDate(start, end)
                  .filterBounds(region)
                  .filter(ee.Filter.lt('CLOUDY_PIXEL_PERCENTAGE', 30)))  # adjust cloud filter
    if collection.size().getInfo() == 0:
        print(f"No images for {year}-{month:02d}")
        return
    composite = collection.select(['B8', 'B4']).median().normalizedDifference(['B8', 'B4']).rename('NDVI')
    task = ee.batch.Export.image.toDrive(
        image=composite.clip(region),
        description=desc,
        folder=drive_folder,
        fileNamePrefix=desc,
        scale=scale,
        region=region.getInfo()['coordinates'],
        maxPixels=1e13
    )
    task.start()
    print(f"Started export {desc}")

# loop months
for year in range(start_year, end_year + 1):
    for month in range(1, 13, month_interval):
        # avoid future months beyond today if desired
        now = datetime.utcnow()
        if datetime(year, month, 1) > now:
            continue
        desc = f"ndvi_{year}{month:02d}"
        export_month(year, month, desc)
