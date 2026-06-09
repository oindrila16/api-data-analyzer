import requests
import streamlit as st

def get_weather(city):
    try:
        api_key = st.secrets.get("OPENWEATHER_API_KEY")
    except Exception:
        api_key = None

    if not api_key:
        return {"error": "OpenWeather API key is not configured in secrets."}

    url = "http://api.openweathermap.org/data/2.5/weather"

    params = {
        "q": city,
        "appid": api_key,
        "units": "metric"
    }

    try:
        response = requests.get(url, params=params, timeout=10)
        data = response.json()
        if response.status_code != 200:
            return {
                "error": data.get("message", "API request failed"),
                "cod": data.get("cod")
            }
        return data
    except Exception as e:
        return {"error": f"Failed to connect to weather service: {str(e)}"}