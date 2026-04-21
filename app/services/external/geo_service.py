from app.core.http_client import get_client
from app.core.logger import get_logger

logger = get_logger(__name__)

async def search_city(query: str):
    logger.info(f"Searching cities for query: {query}")
    try:
        client = await get_client()
        url = "https://geocoding-api.open-meteo.com/v1/search"
        res = await client.get(url, params={"name": query})
        res.raise_for_status()
        data = res.json()
        if "results" not in data:
            logger.warning(f"No results found for query: {query}")
            return []
        cities = [
            {
                "name": item["name"],
                "country": item["country"],
                "display": f"{item['name']}, {item['country']}"
            }
            for item in data["results"][:5]
        ]
        logger.info(f"Found {len(cities)} cities for query: {query}")
        return cities
    except Exception:
        logger.error(f"Error while searching city: {query}", exc_info=True)
        raise

async def get_coordinates(city: str):
    logger.info(f"Fetching coordinates for city: {city}")
    try:
        client = await get_client()
        url = "https://geocoding-api.open-meteo.com/v1/search"
        res = await client.get(url, params={"name": city})
        res.raise_for_status()
        data = res.json()
        if "results" not in data:
            logger.warning(f"City not found: {city}")
            raise ValueError("City not found")
        result = data["results"][0]
        coords = {
            "lat": result["latitude"],
            "lon": result["longitude"],
            "country": result["country"]
        }
        logger.info(f"Coordinates fetched for {city}: {coords}")
        return coords
    except Exception:
        logger.error(f"Error fetching coordinates for {city}", exc_info=True)
        raise