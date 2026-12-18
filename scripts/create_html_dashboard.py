# create_html_dashboard.py
import plotly.express as px
import pandas as pd
import numpy as np
from pathlib import Path
import webbrowser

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

# --- Calculate correlations ---
corr_temp = np.corrcoef(avg_ndvi, temperature)[0, 1]
corr_rain = np.corrcoef(avg_ndvi, rainfall)[0, 1]
corr_matrix = df[["NDVI", "Temperature (°C)", "Rainfall (mm)"]].corr()

# --- Plot 1: NDVI vs Climate Trends ---
fig_line = px.line(
    df,
    x="Month",
    y=["NDVI", "Temperature (°C)", "Rainfall (mm)"],
    markers=True,
    title="🌿 NDVI vs Climate Parameters (2025)",
)
fig_line.update_layout(
    plot_bgcolor="#0a192f",
    paper_bgcolor="#0a192f",
    font=dict(color="white"),
    title_font=dict(size=22),
    legend=dict(bgcolor="rgba(255,255,255,0.1)", bordercolor="white")
)

# --- Plot 2: Correlation Heatmap ---
fig_heat = px.imshow(
    corr_matrix,
    text_auto=True,
    color_continuous_scale="Viridis",
    title="🔥 NDVI–Climate Correlation Heatmap",
)
fig_heat.update_layout(
    plot_bgcolor="#0a192f",
    paper_bgcolor="#0a192f",
    font=dict(color="white"),
    title_font=dict(size=22),
    coloraxis_colorbar=dict(title="Correlation"),
)

# --- HTML Output Path ---
out_file = Path(__file__).parent / "Satellite_BI_Dashboard_2025.html"

# --- HTML Template ---
html = f"""
<html>
<head>
    <title>Satellite BI Dashboard 2025</title>
    <script src="https://cdn.plot.ly/plotly-latest.min.js"></script>
    <style>
        body {{
            background: linear-gradient(135deg, #0a192f, #1e3c72);
            color: #f0f0f0;
            font-family: 'Segoe UI', sans-serif;
            margin: 0;
            padding: 0;
        }}
        .header {{
            background: linear-gradient(90deg, #1e3c72, #2a5298);
            padding: 30px;
            text-align: center;
            font-size: 2.2em;
            color: white;
            letter-spacing: 1px;
            font-weight: bold;
        }}
        .section {{
            margin: 40px auto;
            width: 90%;
            padding: 20px;
            background: rgba(255, 255, 255, 0.08);
            border-radius: 15px;
            box-shadow: 0 4px 20px rgba(0,0,0,0.4);
        }}
        .metrics {{
            display: flex;
            justify-content: space-around;
            font-size: 1.3em;
            margin-top: 10px;
        }}
        .metric-box {{
            background: rgba(255,255,255,0.1);
            padding: 20px;
            border-radius: 10px;
            width: 40%;
            text-align: center;
            color: #00ffcc;
        }}
        .footer {{
            text-align: center;
            padding: 20px;
            font-size: 0.9em;
            opacity: 0.7;
        }}
        table {{
            width: 100%;
            border-collapse: collapse;
            margin-top: 15px;
            color: white;
        }}
        th, td {{
            padding: 10px;
            border: 1px solid rgba(255,255,255,0.2);
            text-align: center;
        }}
        th {{
            background-color: rgba(255,255,255,0.1);
        }}
    </style>
</head>

<body>
    <div class="header">🛰️ Satellite BI Dashboard (2025)</div>

    <div class="section">
        <h2>📊 Correlation Insights</h2>
        <div class="metrics">
            <div class="metric-box">
                🌡️ NDVI–Temperature Correlation<br><b>{corr_temp:.3f}</b>
            </div>
            <div class="metric-box">
                🌧️ NDVI–Rainfall Correlation<br><b>{corr_rain:.3f}</b>
            </div>
        </div>
    </div>

    <div class="section">
        <h2>📈 NDVI vs Climate Trends</h2>
        {fig_line.to_html(full_html=False, include_plotlyjs=False)}
    </div>

    <div class="section">
        <h2>🔥 Correlation Heatmap</h2>
        {fig_heat.to_html(full_html=False, include_plotlyjs=False)}
    </div>

    <div class="section">
        <h2>🗂 NDVI & Climate Data (2025)</h2>
        {df.to_html(index=False)}
    </div>

    <div class="footer">
        <p>✨ Developed by <b>Sandhiya Sri</b> | Integrated M.Tech Data Science | VIT Vellore</p>
    </div>
</body>
</html>
"""

# --- Write HTML file ---
out_file.write_text(html, encoding="utf-8")
print(f"✅ Dashboard saved to: {out_file}")
webbrowser.open(out_file.as_uri())
