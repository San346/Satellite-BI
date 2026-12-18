# ndvi_heatmap.py
import plotly.express as px
import pandas as pd
import numpy as np
import webbrowser
from pathlib import Path

# --- Data setup ---
months = ["Jan","Feb","Mar","Apr","May","Jun","Jul","Aug","Sep","Oct","Nov","Dec"]
avg_ndvi = [0.42, 0.45, 0.50, 0.55, 0.60, 0.58, 0.52, 0.48, 0.46, 0.43, 0.40, 0.38]
temperature = [24, 26, 29, 32, 34, 33, 31, 30, 29, 27, 25, 24]
rainfall = [12, 18, 25, 40, 80, 120, 150, 130, 90, 50, 20, 10]

# --- Create DataFrame ---
df = pd.DataFrame({
    "Month": months,
    "NDVI": avg_ndvi,
    "Temperature (°C)": temperature,
    "Rainfall (mm)": rainfall
})

# --- Calculate correlation matrix ---
corr_matrix = df[["NDVI", "Temperature (°C)", "Rainfall (mm)"]].corr()

# --- Create interactive heatmap ---
fig = px.imshow(
    corr_matrix,
    text_auto=True,
    color_continuous_scale="RdYlGn",
    title="🌡️ NDVI–Climate Correlation Heatmap (2025)",
)

fig.update_layout(
    title_font=dict(size=22, family="Arial"),
    coloraxis_colorbar=dict(title="Correlation Strength"),
    margin=dict(l=50, r=50, t=80, b=50),
)

# --- Save as HTML ---
out_file = Path(__file__).parent / "ndvi_correlation_heatmap.html"
fig.write_html(out_file)
print("✅ Heatmap saved to:", out_file)

# --- Open automatically in browser ---
webbrowser.open(out_file.as_uri())
