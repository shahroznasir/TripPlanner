from app.core.http_client import get_client

async def get_coordinates(city: str) -> dict:
    client = await get_client()

    url = "https://geocoding-api.open-meteo.com/v1/search"
    res = await client.get(url, params={"name": city})

    res.raise_for_status()
    data = res.json()

    if "results" not in data:
        raise ValueError("Invalid city")

    result = data["results"][0]

    return {
        "lat": result["latitude"],
        "lon": result["longitude"],
        "country": result["country"]
    }