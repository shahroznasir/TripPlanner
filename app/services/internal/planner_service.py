import asyncio
from app.services.external.geo_service import get_coordinates
from app.services.external.weather_service import get_weather
from app.services.external.country_service import get_country_info
from app.services.internal.cost_service import estimate_cost
from app.mappers.trip_mapper import map_to_trip_response
from app.core.logger import get_logger

logger = get_logger(__name__)

def calculate_score(weather: dict, cost: dict) -> dict:
    score = 0
    if 18 <= weather["avg_temp"] <= 30:
        score += 40
    else:
        score += 20
    if weather["rain_probability"] < 30:
        score += 30
    else:
        score += 10
    if cost["total"] < 60000:
        score += 30
    else:
        score += 15
    if score >= 80:
        rating = "Excellent"
    elif score >= 60:
        rating = "Good"
    else:
        rating = "Not Ideal"

    return {
        "score": score,
        "rating": rating
    }

async def build_trip_plan(city: str):
    logger.info(f"Building trip plan for city: {city}")
    try:
        coords = await get_coordinates(city)
        lat = coords["lat"]
        lon = coords["lon"]
        country = coords["country"]
        logger.info(f"Coordinates resolved: {coords}")
        logger.info("Calling weather and country APIs in parallel")
        weather, country_info = await asyncio.gather(
            get_weather(lat, lon),
            get_country_info(country)
        )
        logger.info("External API data fetched successfully")
        cost = estimate_cost(days=3)
        logger.info(f"Cost calculated: {cost}")
        analysis = calculate_score(weather, cost)
        logger.info(f"Analysis computed: {analysis}")
        result = {
            "destination": city,
            "weather": weather,
            "cost": cost,
            "country_info": country_info,
            "analysis": analysis
        }
        mapped_response = map_to_trip_response(result)
        logger.info(f"Trip plan successfully built for {city}")
        return mapped_response
    except Exception:
        logger.error(f"Failed to build trip plan for {city}", exc_info=True)
        raise