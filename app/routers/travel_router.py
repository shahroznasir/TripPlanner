from fastapi import APIRouter, Query, HTTPException
from app.services.external.geo_service import search_city
from app.services.internal.planner_service import build_trip_plan
from app.services.internal.search_service import handle_search
from app.schemas.response import TripResponse

router = APIRouter(
    prefix="/travel",
    tags=["Travel"]
)

@router.get("/search-city")
async def search_city_api(query: str = Query(..., min_length=2)):
    try:
        return await search_city(query)
    except Exception:
        raise HTTPException(status_code=500, detail="Failed to fetch city suggestions")

@router.get("/city/{city}", response_model=TripResponse)
async def get_city(city: str):
    try:
        return await build_trip_plan(city)
    except ValueError:
        raise HTTPException(status_code=404, detail="City not found")
    except Exception:
        raise HTTPException(status_code=500, detail="Something went wrong")

@router.get("/search")
async def smart_search(query: str = Query(..., min_length=2)):
    try:
        return await handle_search(query)
    except Exception:
        raise HTTPException(status_code=500, detail="Search failed")