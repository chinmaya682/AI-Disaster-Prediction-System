import streamlit as st
import folium
from streamlit_folium import st_folium
import pandas as pd

# -----------------------------
# PAGE CONFIG
# -----------------------------
st.set_page_config(
    page_title="AI Disaster Intelligence Platform",
    page_icon="🌍",
    layout="wide"
)

# -----------------------------
# CUSTOM CSS
# -----------------------------
st.markdown("""
<style>

.stApp {
    background-color: #0f172a;
}

.main-title {
    color: white;
    font-size: 40px;
    font-weight: bold;
}

.sub-title {
    color: #94a3b8;
    font-size: 16px;
}

.card {
    background-color: #1e293b;
    padding: 20px;
    border-radius: 15px;
    text-align: center;
    color: white;
    margin-bottom: 10px;
}

</style>
""", unsafe_allow_html=True)

# -----------------------------
# HEADER
# -----------------------------
st.markdown(
    '<div class="main-title">🌍 AI Disaster Intelligence Platform</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="sub-title">Flood & Cyclone Prediction Dashboard</div>',
    unsafe_allow_html=True
)

st.write("")

# -----------------------------
# SIDEBAR
# -----------------------------
with st.sidebar:
    st.title("Navigation")

    page = st.radio(
        "Select Page",
        [
            "Dashboard",
            "Flood Prediction",
            "Cyclone Prediction",
            "Global Risk Map"
        ]
    )

# ==================================================
# DASHBOARD
# ==================================================
if page == "Dashboard":

    c1, c2, c3, c4 = st.columns(4)

    c1.metric("🌊 Flood Risk", "82%", "+5%")
    c2.metric("🌪 Cyclone Risk", "67%", "+3%")
    c3.metric("⚠ Active Alerts", "12")
    c4.metric("🌦 Weather Status", "Stormy")

    st.write("")
    st.subheader("Risk Trend")

    risk_data = pd.DataFrame({
        "Day": [1, 2, 3, 4, 5, 6, 7],
        "Risk": [20, 25, 40, 55, 60, 75, 82]
    })

    st.line_chart(
        risk_data.set_index("Day")
    )

# ==================================================
# FLOOD PAGE
# ==================================================
elif page == "Flood Prediction":

    st.header("🌊 Flood Prediction")

    rainfall = st.slider("Rainfall (mm)", 0, 300, 120)
    humidity = st.slider("Humidity (%)", 0, 100, 80)
    water_level = st.slider("Water Level (m)", 0, 10, 5)

    if st.button("Predict Flood Risk"):

        risk = (rainfall * 0.4 +
                humidity * 0.2 +
                water_level * 10)

        risk = min(100, int(risk))

        if risk > 70:
            st.error(f"🔴 High Flood Risk ({risk}%)")
        elif risk > 40:
            st.warning(f"🟡 Medium Flood Risk ({risk}%)")
        else:
            st.success(f"🟢 Low Flood Risk ({risk}%)")

# ==================================================
# CYCLONE PAGE
# ==================================================
elif page == "Cyclone Prediction":

    st.header("🌪 Cyclone Prediction")

    wind = st.slider("Wind Speed (km/h)", 0, 250, 100)
    pressure = st.slider("Pressure (hPa)", 900, 1050, 980)
    humidity = st.slider("Humidity (%)", 0, 100, 85)

    if st.button("Predict Cyclone Risk"):

        risk = (
            wind * 0.4 +
            (1050 - pressure) * 0.4 +
            humidity * 0.2
        )

        risk = min(100, int(risk))

        if risk > 70:
            st.error(f"🔴 High Cyclone Risk ({risk}%)")
        elif risk > 40:
            st.warning(f"🟡 Medium Cyclone Risk ({risk}%)")
        else:
            st.success(f"🟢 Low Cyclone Risk ({risk}%)")

# ==================================================
# GLOBAL MAP
# ==================================================
elif page == "Global Risk Map":

    st.header("🗺 Global Disaster Risk Map")

    world_map = folium.Map(
        location=[20, 0],
        zoom_start=2,
        tiles="CartoDB Dark_Matter"
    )

    locations = [
        ("India", 20.5937, 78.9629, 82),
        ("Bangladesh", 23.6850, 90.3563, 90),
        ("Japan", 35.6762, 139.6503, 40),
        ("USA", 37.0902, -95.7129, 25),
        ("Philippines", 12.8797, 121.7740, 75)
    ]

    for country, lat, lon, risk in locations:

        if risk > 70:
            color = "red"
        elif risk > 40:
            color = "orange"
        else:
            color = "green"

        folium.CircleMarker(
            location=[lat, lon],
            radius=15,
            color=color,
            fill=True,
            fill_color=color,
            fill_opacity=0.8,
            popup=f"{country}<br>Risk: {risk}%"
        ).add_to(world_map)

    st_folium(world_map, width=1200, height=600)