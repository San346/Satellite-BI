import streamlit as st
import pandas as pd
import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt

# --- Page setup ---
st.set_page_config(page_title="Satellite BI Dashboard 2025", layout="wide")
st.title("🛰️ Satellite BI Dashboard (2025)")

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

# --- Correlation calculation ---
corr_temp = np.corrcoef(avg_ndvi, temperature)[0,1]
corr_rain = np.corrcoef(avg_ndvi, rainfall)[0,1]

col1, col2 = st.columns(2)
col1.metric("🌡️ NDVI–Temperature Correlation", f"{corr_temp:.3f}")
col2.metric("🌧️ NDVI–Rainfall Correlation", f"{corr_rain:.3f}")

# --- Trend Plot ---
st.markdown("## 📊 NDVI vs Climate Trends (2025)")

# Center the plot using columns
left, center, right = st.columns([1, 4, 1])
with center:
    fig, ax = plt.subplots(figsize=(10, 5))
    ax.plot(months, avg_ndvi, 'g*-', label='NDVI', linewidth=2.5, markersize=8)
    ax.plot(months, temperature, 'r^-', label='Temperature (°C)', linewidth=2, markersize=6)
    ax.plot(months, rainfall, 'b--', label='Rainfall (mm)', linewidth=2)
    ax.set_xlabel("Month")
    ax.set_ylabel("Value")
    ax.set_title("NDVI vs Temperature & Rainfall (2025)", fontsize=14, fontweight='bold', pad=15)
    ax.grid(True, linestyle='--', alpha=0.6)
    ax.legend()
    plt.tight_layout(pad=3)
    st.pyplot(fig)

st.markdown("<br>", unsafe_allow_html=True)

# --- Data Table ---
st.markdown("## 🗂 NDVI & Climate Data (2025)")
st.dataframe(data.style.background_gradient(cmap="Greens"))

st.markdown("<br>", unsafe_allow_html=True)

# --- Heatmap ---
st.markdown("## 🌡️ NDVI–Climate Correlation Heatmap")
corr_matrix = data[["NDVI", "Temperature (°C)", "Rainfall (mm)"]].corr()

centered = st.columns([1, 2, 1])[1]
with centered:
    fig, ax = plt.subplots(figsize=(5.5, 3.5))
    sns.heatmap(corr_matrix, annot=True, cmap="coolwarm", fmt=".2f",
                linewidths=0.5, cbar=True, ax=ax)
    ax.set_title("Correlation Heatmap", fontsize=13, fontweight='bold', pad=10)
    plt.tight_layout(pad=2)
    st.pyplot(fig)

st.markdown("<br>", unsafe_allow_html=True)

# --- Prediction Section ---
st.markdown("## 🤖 Predict Future NDVI Values")
st.info("Adjust the sliders below to simulate future climate conditions 🌤️")

future_temp = st.slider("Future Temperature (°C)", 20, 40, 30)
future_rain = st.slider("Future Rainfall (mm)", 0, 200, 100)

# Simple regression-like prediction model
coeff_temp = 0.015  # sensitivity of NDVI to temperature
coeff_rain = 0.002  # sensitivity of NDVI to rainfall
base_ndvi = 0.3

predicted_ndvi = base_ndvi + coeff_temp * future_temp + coeff_rain * (future_rain / 10)
predicted_ndvi = round(min(predicted_ndvi, 1.0), 3)  # NDVI max capped at 1.0

st.success(f"🌿 **Predicted NDVI for given conditions:** {predicted_ndvi}")

# --- Insight Section ---
st.markdown("## 🧠 Insight & Interpretation")
st.success(f"""
- **Higher NDVI** correlates with **warmer temperatures** ({corr_temp:.2f})  
- **Moderate correlation** with rainfall ({corr_rain:.2f})  
- Vegetation thrives during **warm and moderately wet months**  
- Predicted NDVI = {predicted_ndvi}, showing how NDVI reacts to changing climate  
""")

st.caption("✨ Generated as part of *Satellite BI 2025 Project* | Sandhiya Sri 🌍")
