import asyncio

from app.services.external.geo_service import GeoService
from app.services.external.weather_service import WeatherService
from app.services.external.country_service import CountryService
from app.services.internal.cost_service import CostService
from app.mappers.trip_mapper import map_to_trip_response

class PlannerService:
    def __init__(self):
        self.geo_service = GeoService()
        self.weather_service = WeatherService()
        self.country_service = CountryService()
        self.cost_service = CostService()

    async def build_trip_plan(self, city: str):
        coords = await self.geo_service.get_coordinates(city)
        lat = coords["lat"]
        lon = coords["lon"]
        country = coords["country"]
        weather, country_info = await asyncio.gather(
            self.weather_service.get_weather(lat, lon),
            self.country_service.get_country_info(country)
        )
        cost = self.cost_service.estimate_cost(days=3)
        result = {
            "destination": city,
            "weather": weather,
            "cost": cost,
            "country_info": country_info,
            "analysis": {
                "score": 75,
                "rating": "Good"
            }
        }
        return map_to_trip_response(result)