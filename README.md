# 🌍 Real-Time Climate Disaster Information System

A Streamlit-based web dashboard that provides **live weather data**, **global disaster information**, and an **interactive map** to visualize climate-related events in real time.

---

## 🚀 Features

✅ **Live Weather Data**
- Fetches current temperature, humidity, and wind speed for any city using the **OpenWeather API**.  
- Displays condition updates in real time.

✅ **Global Disaster Feed**
- Retrieves the latest disaster information from the **ReliefWeb API (UN OCHA)**.  
- Shows a table of recent global disaster events such as floods, earthquakes, and heatwaves.

✅ **Interactive Disaster Map**
- Uses **Plotly Mapbox** to visualize disaster locations.  
- Includes fallback demo data (Pakistan, India, Nepal, etc.) to ensure the map always displays.

✅ **Safety Tips Sidebar**
- Displays simple, practical safety guidelines for various disaster types.

---

🧠 Tech Stack

| Component | Description |
|------------|-------------|
| **Language** | Python 3 |
| **Framework** | Streamlit |
| **APIs** | OpenWeather, ReliefWeb, Nominatim (OpenStreetMap) |
| **Libraries** | `streamlit`, `requests`, `pandas`, `plotly` |

---

⚙️ Installation Guide

### 1️⃣ Clone the Repository
```bash
git clone https://github.com/your-username/climate-disaster-dashboard.git
cd climate-disaster-dashboard
