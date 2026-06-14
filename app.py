import streamlit as st
import requests
import pandas as pd
import os
from dotenv import load_dotenv
import plotly.graph_objects as go
from streamlit_autorefresh import st_autorefresh

load_dotenv()

CHANNEL_ID = os.getenv("THINGSPEAK_CHANNEL_ID")
READ_KEY = os.getenv("THINGSPEAK_READ_KEY")

st.set_page_config(page_title="Air Quality Pro Dashboard", layout="wide")

# ================= AUTO REFRESH =================
st_autorefresh(interval=15000, key="refresh")

# ================= TITLE =================
st.markdown("""
    <h1 style='text-align: center; color: #00C2FF;'>
    🌍 Smart IoT Air Quality Monitoring System
    </h1>
""", unsafe_allow_html=True)

# ================= FETCH DATA =================
url = f"https://api.thingspeak.com/channels/{CHANNEL_ID}/feeds.json?api_key={READ_KEY}&results=20"

data = requests.get(url).json()
feeds = data["feeds"]

gas, temp, hum, aqi_list = [], [], [], []

# ================= PROCESS DATA =================
for f in feeds:
    if f["field1"] is None:
        continue

    g = float(f["field1"])
    t = float(f["field2"])
    h = float(f["field3"])

    gas.append(g)
    temp.append(t)
    hum.append(h)

    # 🔥 FIXED AQI SCALING (IMPORTANT)
    aqi = (g * 0.03) + (t * 1.5) + (h * 1.2)
    aqi_list.append(aqi)

df = pd.DataFrame({
    "Gas": gas,
    "Temp": temp,
    "Humidity": hum,
    "AQI": aqi_list
})

latest_aqi = df["AQI"].iloc[-1]
latest_gas = df["Gas"].iloc[-1]
latest_temp = df["Temp"].iloc[-1]

# ================= STATUS =================
if latest_aqi < 50:
    status = "🟢 GOOD AIR"
    color = "#2ecc71"
elif latest_aqi < 100:
    status = "🟡 MODERATE AIR"
    color = "#f1c40f"
elif latest_aqi < 150:
    status = "🟠 POOR AIR"
    color = "#e67e22"
else:
    status = "🔴 HAZARDOUS AIR"
    color = "#e74c3c"

# ================= ANIMATED CARDS =================
st.markdown(f"""
<style>
.card {{
    padding: 20px;
    border-radius: 15px;
    background: linear-gradient(135deg, #1f1f2e, #2c3e50);
    color: white;
    text-align: center;
    box-shadow: 0px 0px 20px rgba(0,0,0,0.4);
    transition: 0.3s;
}}

.card:hover {{
    transform: scale(1.05);
}}

.title {{
    font-size: 18px;
    color: #aaa;
}}

.value {{
    font-size: 28px;
    font-weight: bold;
    color: {color};
}}
</style>
""", unsafe_allow_html=True)

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown(f"""
    <div class='card'>
        <div class='title'>AQI Index</div>
        <div class='value'>{latest_aqi:.2f}</div>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown(f"""
    <div class='card'>
        <div class='title'>Gas Level</div>
        <div class='value'>{latest_gas}</div>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown(f"""
    <div class='card'>
        <div class='title'>Status</div>
        <div class='value'>{status}</div>
    </div>
    """, unsafe_allow_html=True)

# ================= GAUGE =================
fig = go.Figure(go.Indicator(
    mode="gauge+number",
    value=latest_aqi,
    title={"text": "Air Quality Index"},
    gauge={
        "axis": {"range": [0, 200]},
        "bar": {"color": color},
        "steps": [
            {"range": [0, 50], "color": "green"},
            {"range": [50, 100], "color": "yellow"},
            {"range": [100, 150], "color": "orange"},
            {"range": [150, 200], "color": "red"},
        ],
    }
))

st.plotly_chart(fig, use_container_width=True)

# ================= CHARTS =================
st.subheader("📊 Live Sensor Trends")

st.line_chart(df["Gas"])
st.line_chart(df["Temp"])
st.line_chart(df["Humidity"])
st.line_chart(df["AQI"])

# ================= TABLE =================
st.subheader("📋 Data Logs")
st.dataframe(df)