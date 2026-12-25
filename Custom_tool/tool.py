import requests
from langchain.tools import tool


@tool
def get_weather(city: str) -> str:
    """Get current temperature and weather details for a given city."""

    try:
        # Get city coordinates
        geo_url = "https://geocoding-api.open-meteo.com/v1/search"

        geo_response = requests.get(
            geo_url,
            params={"name": city, "count": 1, "language": "en"},
            timeout=15
        )
        geo_response.raise_for_status()

        geo_data = geo_response.json()

        if not geo_data.get("results"):
            return f"City {city} not found."

        location = geo_data["results"][0]

        latitude = location["latitude"]
        longitude = location["longitude"]

        # Get current weather
        weather_url = "https://api.open-meteo.com/v1/forecast"

        response = requests.get(
            weather_url,
            params={
                "latitude": latitude,
                "longitude": longitude,
                "current": "temperature_2m,relative_humidity_2m,apparent_temperature,weather_code,wind_speed_10m",
                "timezone": "auto"
            },
            timeout=15
        )

        response.raise_for_status()
        data = response.json()
        current = data["current"]

        return f"""
Weather Report: {location['name']}, {location.get('country', '')}

Temperature: {current['temperature_2m']}°C
Feels Like: {current['apparent_temperature']}°C
Humidity: {current['relative_humidity_2m']}%
Wind Speed: {current['wind_speed_10m']} km/h
Weather Code: {current['weather_code']}
Updated At: {current['time']}
"""

    except requests.RequestException as e:
        return f"Weather API Error: {e}"