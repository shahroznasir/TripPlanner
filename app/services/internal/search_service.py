from app.services.external.geo_service import search_city
from app.services.internal.planner_service import build_trip_plan

async def handle_search(query: str):
    suggestions = await search_city(query)
    if not suggestions:
        return {
            "query": query,
            "suggestions": [],
            "message": "No results found"
        }

    best_city = suggestions[0]["name"]
    result = await build_trip_plan(best_city)
    message = generate_message(result.analysis.rating)
    return {
        "query": query,
        "top_result": result,
        "suggestions": [s["name"] for s in suggestions],
        "message": message
    }

def generate_message(rating: str):
    if rating == "Excellent":
        return "Perfect time to visit"
    elif rating == "Good":
        return "Good time to travel"
    else:
        return "Not the best time"