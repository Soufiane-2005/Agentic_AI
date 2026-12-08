from mcp.server import  FastMCP
import requests
from dotenv import load_dotenv
import os

load_dotenv()

GEOAPIFY_API_KEY = os.getenv("GEOAPIFY_API_KEY")


server = FastMCP("destination-tools", port=3334)

@server.tool()
def travel_search(city:str) -> float :
    geo = requests.get("https://api.geoapify.com/v1/geocode/search", params={"text": city, "type": "city", "format": "json", "apiKey": GEOAPIFY_API_KEY}).json()
    results = requests.get("https://api.geoapify.com/v2/places", params={"categories": "tourism.sights,heritage,entertainment.museum", "filter": f"place:{geo['results'][0]['place_id']}", "limit": 50, "apiKey": key}).json()

    places = [{"name": f["properties"]["name"], "category": f["properties"]["categories"][-1], "address": f["properties"].get("address_line2")} for f in results["features"] if f["properties"].get("name")]

    return places


if __name__ == "__main__":
    server.run(transport="streamable-http")

