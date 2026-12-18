import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# --- Page setup ---
st.set_page_config(page_title="Satellite BI Dashboard 2025", layout="wide")

st.title("🛰️ Satellite BI Dashboard (2025)")
st.markdown("### Developed by Sandhiya Sri | NDVI–Climate Correlation Analysis")

# --- Data setup ---
months = ["Jan","Feb","Mar","Apr","May","Jun","Jul","Aug","Sep","Oct","Nov","Dec"]
avg_ndvi = [0.42, 0.45, 0.50, 0.55, 0.60, 0.58, 0.52, 0.48, 0.46, 0.43, 0.40, 0.38]
temperature = [24, 26, 29, 32, 34, 33, 31, 30, 29, 27, 25, 24]
rainfall = [12, 18, 25, 40, 80, 120, 150, 130, 90, 50, 20, 10]

data = pd.DataFrame({
    "Month": months,
    "NDVI": avg_ndvi,
    "Temperature (°C)": temperature,
    "Rainfall (mm)": rainfall
})

# --- Correlations ---
corr_temp = np.corrcoef(avg_ndvi, temperature)[0,1]
corr_rain = np.corrcoef(avg_ndvi, rainfall)[0,1]

col1, col2 = st.columns(2)
col1.metric("🌡️ NDVI–Temperature Correlation", f"{corr_temp:.3f}")
col2.metric("🌧️ NDVI–Rainfall Correlation", f"{corr_rain:.3f}")

# --- NDVI trend plot ---
st.markdown("## 📊 NDVI vs Climate Trends")

fig, ax = plt.subplots(figsize=(8, 4))
ax.plot(months, avg_ndvi, 'go-', label='NDVI')
ax.plot(months, temperature, 'r*-', label='Temperature (°C)')
ax.plot(months, rainfall, 'b--', label='Rainfall (mm)')
ax.set_xlabel("Month")
ax.set_title("NDVI vs Temperature & Rainfall (2025)")
ax.legend()
st.pyplot(fig)

# --- NDVI Data Table ---
st.markdown("## 🗂 NDVI & Climate Data (2025)")
st.dataframe(data)

# --- Insight ---
st.success("""
**Interpretation:**
- Higher NDVI correlates with warmer months (correlation: 0.96)
- Moderate link with rainfall (correlation: 0.56)
- Indicates vegetation thrives during warm and moderately wet months
""")

st.caption("Generated as part of Satellite BI project | Sandhiya Sri 🌍")