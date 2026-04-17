import asyncio
from app.services.external import (
    get_coordinates,
    get_weather,
    get_country_info
)
from app.services.internal.cost_service import estimate_cost

async def build_trip_plan(city: str, days: int, budget: float) -> dict:
    # Step 1: get coordinates
    coords = await get_coordinates(city)

    lat = coords["lat"]
    lon = coords["lon"]
    country = coords["country"]

    # Step 2: parallel calls
    weather_task = get_weather(lat, lon)
    country_task = get_country_info(country)

    weather, country_info = await asyncio.gather(
        weather_task,
        country_task
    )

    # Step 3: cost calculation
    cost = estimate_cost(days)

    # Step 4: budget check
    status = "Within Budget" if cost["total"] <= budget else "Over Budget"

    return {
        "destination": city,
        "weather": weather,
        "cost": cost,
        "budget_status": status,
        "country_info": country_info
    }