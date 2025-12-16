import streamlit as st
import pandas as pd
from datetime import datetime

# Page configuration
st.set_page_config(page_title="AI Predictive Maintenance - Solar System", layout="centered")
st.title("☀️ AI-Based Predictive Maintenance for Solar Power System")

st.write("AI-based system to predict maintenance needs using key solar parameters.")

# Initialize session data
if "data" not in st.session_state:
    st.session_state.data = []

# ---------------- INPUT PARAMETERS ----------------
st.header("📊 Solar System Parameters")

panel_temp = st.slider("Panel Temperature (°C)", 0, 100, 35)
irradiance = st.slider("Solar Irradiance (W/m²)", 0, 1200, 800)
output_power = st.slider("Actual Output Power (kW)", 0, 500, 350)
voltage = st.slider("Voltage (V)", 0, 1000, 600)
current = st.slider("Current (A)", 0, 500, 300)
dust_level = st.slider("Dust Level (%)", 0, 100, 20)
panel_age = st.slider("Panel Age (Years)", 0, 30, 5)

# ---------------- EXPECTED POWER CALCULATION ----------------
expected_power = irradiance * 0.45  # simple expected power estimation (educational)

# ---------------- AI PREDICTION LOGIC ----------------
st.header("🤖 AI Prediction Result")

risk_score = 0

if panel_temp > 70:
    risk_score += 2
if output_power < expected_power * 0.6:
    risk_score += 2
if dust_level > 60:
    risk_score += 1
if panel_age > 15:
    risk_score += 1
if voltage < 400 or current < 200:
    risk_score += 2

if risk_score <= 2:
    status = "Healthy"
    st.success("✅ System Status: Healthy")
elif risk_score <= 5:
    status = "Maintenance Required"
    st.warning("⚠️ System Status: Maintenance Required")
else:
    status = "High Failure Risk"
    st.error("🚨 System Status: High Failure Risk")

# ---------------- SAVE DATA ----------------
if st.button("💾 Save Prediction Data"):
    st.session_state.data.append({
        "Time": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "Panel Temperature (°C)": panel_temp,
        "Irradiance (W/m²)": irradiance,
        "Expected Power (kW)": round(expected_power, 2),
        "Actual Power (kW)": output_power,
        "Dust Level (%)": dust_level,
        "Panel Age (Years)": panel_age,
        "Risk Score": risk_score,
        "Prediction Result": status
    })
    st.success("Data saved successfully!")

# ---------------- GRAPHICAL RESULTS ----------------
st.header("📈 Graphical Results & Comparison")

if st.session_state.data:
    df = pd.DataFrame(st.session_state.data)
    df = df.set_index("Time")

    st.subheader("🔹 Power Comparison (Expected vs Actual)")
    st.line_chart(df[["Expected Power (kW)", "Actual Power (kW)"]])

    st.subheader("🔹 Temperature & Dust Level Trend")
    st.line_chart(df[["Panel Temperature (°C)", "Dust Level (%)"]])

    st.subheader("🔹 Risk Score Comparison")
    st.bar_chart(df["Risk Score"])

    st.subheader("📊 Maintenance Data Table")
    st.dataframe(df)

    # CSV Download
    csv = df.reset_index().to_csv(index=False).encode("utf-8")
    st.download_button(
        label="⬇️ Download CSV Report",
        data=csv,
        file_name="solar_predictive_maintenance.csv",
        mime="text/csv"
    )
else:
    st.info("No data recorded yet.")

# Footer
st.markdown("---")
st.caption("AI-Based Predictive Maintenance System for Solar Power Plants")
 
