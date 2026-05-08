class SearchService:

    def __init__(self, geo_service, planner_service):
        self.geo_service = geo_service
        self.planner_service = planner_service

    async def handle_search(self, query: str):
        suggestions = await self.geo_service.search_city(query)
        if not suggestions:
            return {
                "query": query,
                "suggestions": [],
                "message": "No results found"
            }
        best_city = suggestions[0]["name"]
        result = await self.planner_service.build_trip_plan(best_city)
        return {
            "query": query,
            "top_result": result,
            "suggestions": [s["name"] for s in suggestions]
        }