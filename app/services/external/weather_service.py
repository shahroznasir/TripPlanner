from app.core.http_client import get_client
from app.core.logger import get_logger

logger = get_logger(__name__)

async def get_weather(lat: float, lon: float):
    logger.info(f"Fetching weather for lat={lat}, lon={lon}")
    try:
        client = await get_client()
        url = "https://api.open-meteo.com/v1/forecast"
        params = {
            "latitude": lat,
            "longitude": lon,
            "daily": "temperature_2m_max,precipitation_probability_max",
            "timezone": "auto"
        }
        res = await client.get(url, params=params)
        res.raise_for_status()
        data = res.json()

        if "daily" not in data:
            logger.warning("Weather API returned no daily data")
            raise ValueError("Invalid weather data")
        daily = data["daily"]
        temps = daily.get("temperature_2m_max", [])
        rain_probs = daily.get("precipitation_probability_max", [])
        if not temps or not rain_probs:
            logger.warning("Missing temperature or precipitation data")
            raise ValueError("Incomplete weather data")
        avg_temp = sum(temps) / len(temps)
        rain = max(rain_probs)
        result = {
            "avg_temp": round(avg_temp, 1),
            "rain_probability": rain
        }
        logger.info(f"Weather fetched successfully: {result}")
        return result
    except Exception:
        logger.error(
            f"Error fetching weather for lat={lat}, lon={lon}",
            exc_info=True
        )
        raise