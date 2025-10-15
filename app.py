# app.py
import os
import time
from datetime import datetime

import pandas as pd
import plotly.express as px
import requests
import streamlit as st

# CONFIGURATIO

st.set_page_config(page_title="🌍 Climate Disaster Dashboard", layout="wide")

# ✅ Your OpenWeather API Key
OPENWEATHER_API_KEY = "5bb9e19072bd051f9134640b489373a8"

st.title("🌍 Real-Time Climate Disaster Information System")
st.markdown("This dashboard shows **live weather data**, **global disasters**, and an interactive **map visualization**.")

# SIDEBAR

st.sidebar.header("🧭 Safety Tips")
st.sidebar.markdown("""
**🌪️ Storm:** Stay indoors and away from windows.  
**🌊 Flood:** Move to higher ground immediately.  
**🔥 Heatwave:** Stay hydrated and avoid sunlight.  
**🌋 Earthquake:** Drop, cover, and hold on.  
**💨 Cyclone:** Secure loose items and stay updated.
""")

# CITY WEATHER SECTION

st.subheader("🏙️ City Weather Information")
city = st.text_input("Enter City Name (e.g., Karachi, Delhi, London)", "Karachi")

if st.button("Get Weather"):
    weather_url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={OPENWEATHER_API_KEY}&units=metric"
    res = requests.get(weather_url)
    if res.status_code == 200:
        data = res.json()
        col1, col2, col3 = st.columns(3)
        col1.metric("🌡️ Temperature (°C)", f"{data['main']['temp']}°C")
        col2.metric("💧 Humidity (%)", f"{data['main']['humidity']}%")
        col3.metric("🌬️ Wind Speed (m/s)", f"{data['wind']['speed']} m/s")
        st.write("**Condition:**", data["weather"][0]["description"].capitalize())
        st.write("**Country:**", data["sys"]["country"])
        st.write("**Last Updated:**", datetime.utcfromtimestamp(data["dt"]).strftime('%Y-%m-%d %H:%M:%S'))
    else:
        st.error("City not found or API error occurred.")


# GLOBAL DISASTER FEED

st.subheader("🌋 Latest Global Disasters (via ReliefWeb API)")

try:
    url = "https://api.reliefweb.int/v1/disasters?appname=hackathon&limit=10"
    res = requests.get(url)
    if res.status_code == 200:
        disasters = res.json()['data']
        disaster_list = []
        country_list = []
        for d in disasters:
            fields = d['fields']
            name = fields.get('name', 'N/A')
            date = fields.get('date', {}).get('created', 'N/A')
            type_ = fields.get('type', [{}])[0].get('name', 'N/A')
            country = fields.get('country', [{}])[0].get('name', 'N/A')
            status = fields.get('status', 'N/A')
            disaster_list.append({
                "Name": name,
                "Country": country,
                "Type": type_,
                "Status": status,
                "Date": date
            })
            if country != "N/A":
                country_list.append(country)

        df = pd.DataFrame(disaster_list)
        st.dataframe(df)

        
        # Get Real Coordinates from Nominatim (OpenStreetMap)
        
        st.write("📍 Mapping Disaster Locations...")
        geo_data = []
        for country in country_list:
            try:
                geo_url = f"https://nominatim.openstreetmap.org/search?country={pakistan}&format=json&limit=1"
                geo_res = requests.get(geo_url, headers={"User-Agent": "climate-app/1.0"})
                if geo_res.status_code == 200 and geo_res.json():
                    loc = geo_res.json()[0]
                    geo_data.append({
                        "Country": country,
                        "Latitude": float(loc['lat']),
                        "Longitude": float(loc['lon']),
                        "Disaster": "Detected"
                    })
                time.sleep(1)
            except:
                continue

        if len(geo_data) > 0:
            map_df = pd.DataFrame(geo_data)
            fig = px.scatter_mapbox(
                map_df,
                lat="Latitude",
                lon="Longitude",
                hover_name="Country",
                color="Disaster",
                zoom=1.5,
                height=500,
                mapbox_style="carto-positron"
            )
            st.plotly_chart(fig, use_container_width=True)
        else:
            st.warning("No coordinates found.")
    else:
        st.warning("Could not fetch disaster data.")
except Exception as e:
    st.error(f"Error fetching data: {e}")
