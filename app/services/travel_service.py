from app.services.external.geo_service import GeoService
from app.services.internal.planner_service import PlannerService
from app.services.internal.search_service import SearchService

class TravelService:
    def __init__(self):
        self.geo_service = GeoService()
        self.planner_service = PlannerService()
        self.search_service = SearchService(
            geo_service=self.geo_service,
            planner_service=self.planner_service
        )

    async def search_cities(self, query: str):
        return await self.geo_service.search_city(query)

    async def get_city_details(self, city: str):
        return await self.planner_service.build_trip_plan(city)

    async def smart_search(self, query: str):
        return await self.search_service.handle_search(query)