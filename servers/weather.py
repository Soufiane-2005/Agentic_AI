from mcp.server import  FastMCP
import requests

WEATHER_CODES = {
    0: "Clear sky", 1: "Mainly clear", 2: "Partly cloudy", 3: "Overcast",
    45: "Fog", 48: "Rime fog",
    51: "Light drizzle", 53: "Drizzle", 55: "Heavy drizzle",
    61: "Light rain", 63: "Rain", 65: "Heavy rain",
    71: "Light snow", 73: "Snow", 75: "Heavy snow",
    80: "Rain showers", 81: "Heavy rain showers", 82: "Violent rain showers",
    95: "Thunderstorm", 96: "Thunderstorm with hail", 99: "Severe thunderstorm with hail",
}

server = FastMCP("weather-tools", port=3336)

@server.tool()
def weather_tool(city, day) :
    geo = requests.get("https://geocoding-api.open-meteo.com/v1/search",params={"name": city, "count": 1},timeout=10,).json()
    
    if not geo.get("results"):
        raise ValueError(f"City not found: {city}")
    
    place = geo["results"][0]

    resp = requests.get(
        "https://api.open-meteo.com/v1/forecast",
        params={
            "latitude": place["latitude"],
            "longitude": place["longitude"],
            "daily": "weather_code,temperature_2m_max,temperature_2m_min,"
                     "precipitation_sum,wind_speed_10m_max",
            "timezone": "auto",
            "start_date": day,
            "end_date": day,
        },
        timeout=10,
    )
    resp.raise_for_status()
    d = resp.json()["daily"]

    return {
        "city": f"{place['name']}, {place.get('country', '')}",
        "date": d["time"][0],
        "condition": WEATHER_CODES.get(d["weather_code"][0], "Unknown"),
        "temp_max_c": d["temperature_2m_max"][0],
        "temp_min_c": d["temperature_2m_min"][0],
        "precipitation_mm": d["precipitation_sum"][0],
        "wind_max_kmh": d["wind_speed_10m_max"][0],
    }


if __name__ == "__main__":
    server.run(transport="streamable-http")

