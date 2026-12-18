# scripts/download_drive_tiles.py
from pydrive.auth import GoogleAuth
from pydrive.drive import GoogleDrive
import os
import time

gauth = GoogleAuth()
gauth.LocalWebserverAuth()  # opens browser for consent
drive = GoogleDrive(gauth)

drive_folder_name = "ndvi_timeseries"
local_folder = os.path.join(os.path.dirname(__file__), "ndvi_timeseries_local")
os.makedirs(local_folder, exist_ok=True)

# find folder id
file_list = drive.ListFile({'q': f"title='{drive_folder_name}' and mimeType='application/vnd.google-apps.folder' and trashed=false"}).GetList()
if not file_list:
    print("Drive folder not found:", drive_folder_name)
    raise SystemExit
folder_id = file_list[0]['id']

# list files inside folder
files = drive.ListFile({'q': f"'{folder_id}' in parents and trashed=false"}).GetList()
print(f"Found {len(files)} files in Drive folder {drive_folder_name}")

for f in files:
    fn = f['title']
    local_path = os.path.join(local_folder, fn)
    if os.path.exists(local_path):
        print("Already downloaded:", fn)
        continue
    print("Downloading:", fn)
    f.GetContentFile(local_path)
    time.sleep(0.2)  # polite delay
print("Download complete to", local_folder)
