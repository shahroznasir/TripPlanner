from app.core.http_client import get_client
from app.core.logger import get_logger

logger = get_logger(__name__)

class GeoService:
    async def search_city(self, query: str):
        logger.info(f"Searching city: {query}")
        client = await get_client()
        url = "https://geocoding-api.open-meteo.com/v1/search"
        res = await client.get(url, params={"name": query})
        res.raise_for_status()
        data = res.json()
        if "results" not in data:
            return []
        return [
            {
                "name": item["name"],
                "country": item["country"],
                "display": f"{item['name']}, {item['country']}"
            }
            for item in data["results"][:5]
        ]

    async def get_coordinates(self, city: str):
        logger.info(f"Fetching coordinates for: {city}")
        client = await get_client()
        url = "https://geocoding-api.open-meteo.com/v1/search"
        res = await client.get(url, params={"name": city})
        res.raise_for_status()
        data = res.json()
        if "results" not in data:
            raise ValueError("City not found")
        result = data["results"][0]
        return {
            "lat": result["latitude"],
            "lon": result["longitude"],
            "country": result["country"]
        }