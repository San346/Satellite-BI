# NDVI Downloader Script (Jan–Dec 2025)
# Author: Sandhiya Sri 🌿

# Folder where files will be saved
$savePath = "C:\Users\sanrenran\OneDrive\satellite-bi\scripts\ndvi_images"

# List of Google Drive file IDs for each month
$ndviFiles = @{
    "Jan2025" = "192NvFiW4Aitit6KFC_XUK64b8smy_2Eu_JAN"
    "Feb2025" = "192NvFiW4Aitit6KFC_XUK64b8smy_2Eu_FEB"
    "Mar2025" = "192NvFiW4Aitit6KFC_XUK64b8smy_2Eu_MAR"
    "Apr2025" = "192NvFiW4Aitit6KFC_XUK64b8smy_2Eu_APR"
    "May2025" = "192NvFiW4Aitit6KFC_XUK64b8smy_2Eu_MAY"
    "Jun2025" = "192NvFiW4Aitit6KFC_XUK64b8smy_2Eu_JUN"
    "Jul2025" = "192NvFiW4Aitit6KFC_XUK64b8smy_2Eu_JUL"
    "Aug2025" = "192NvFiW4Aitit6KFC_XUK64b8smy_2Eu_AUG"
    "Sep2025" = "192NvFiW4Aitit6KFC_XUK64b8smy_2Eu_SEP"
    "Oct2025" = "192NvFiW4Aitit6KFC_XUK64b8smy_2Eu_OCT"
    "Nov2025" = "192NvFiW4Aitit6KFC_XUK64b8smy_2Eu_NOV"
    "Dec2025" = "192NvFiW4Aitit6KFC_XUK64b8smy_2Eu_DEC"
}

# Loop through each month and download
foreach ($month in $ndviFiles.Keys) {
    $fileId = $ndviFiles[$month]
    $outputFile = "$savePath\NDVI_$month.tif"
    $url = "https://drive.google.com/uc?export=download&id=$fileId"

    Write-Host "⬇️ Downloading NDVI data for $month..."
    Invoke-WebRequest -Uri $url -OutFile $outputFile

    Write-Host "✅ Saved: $outputFile`n"
}

Write-Host "All NDVI monthly files (Jan-Dec 2025) downloaded successfully!"
