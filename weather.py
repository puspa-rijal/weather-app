import streamlit as st
import requests
from datetime import datetime

# OpenWeather API key
API_KEY = "530475fef1445039eeb7fe28dd2f67f9"

cities_list = [
    "Kathmandu", "Lalitpur", "Bhaktapur", "Pokhara", "Biratnagar", "Birgunj", "Butwal", "Dharan", "Hetauda",
    "Nepalgunj", "Janakpur", "Dhangadhi", "Tulsipur", "Bharatpur", "Kirtipur", "Gorkha", "Palpa", "Baglung",
    "Bhadrapur", "Rajbiraj", "Inaruwa", "Lahan", "Gaighat", "Banepa", "Dhankuta", "Tansen", "Siraha", "Chandrapur",
    "Kohalpur", "Tikapur", "Ilam", "Damauli", "Beni", "Phidim"
]

st.set_page_config(page_title="Puspa's Weather App", page_icon="⛅", layout="centered")

st.title("🌦 Puspa's Weather App")
st.markdown("Select a city from the dropdown to get current weather information.")

city = st.selectbox("Select City", cities_list)

if st.button("Get Weather"):
    try:
        url = f"https://api.openweathermap.org/data/2.5/weather?q="+city+"&appid=530475fef1445039eeb7fe28dd2f67f9"
        data = requests.get(url).json()

        if data.get("cod") != 200:
            st.error(f"Error: {data.get('message', 'Unable to fetch weather')}")
        else:
            weather_main = data["weather"][0]["main"]
            weather_desc = data["weather"][0]["description"].capitalize()
            temp_c = round(data["main"]["temp"] - 273.15, 2)
            temp_f = round((temp_c * 9/5) + 32, 2)
            icon_code = data["weather"][0]["icon"]
            icon_url = f"http://openweathermap.org/img/wn/{icon_code}@2x.png"
            current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

            
            st.image(icon_url)
            st.subheader(f"Weather in {city}")
            st.write(f"**Climate:** {weather_main}")
            st.write(f"**Description:** {weather_desc}")
            st.write(f"**Temperature:** {temp_c}°C / {temp_f}°F")
            st.caption(f"Last updated: {current_time}")

    except Exception as e:
        st.error("An error occurred while fetching the weather data.")

# Footer
st.markdown("---")
st.markdown("**THANK YOU FOR USING WEATHER APP - PUSPA RIJAL**")
