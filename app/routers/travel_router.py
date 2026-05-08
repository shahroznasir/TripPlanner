from fastapi import APIRouter, Query, HTTPException, Depends
from app.schemas.response import TripResponse
from app.services.travel_service import TravelService
from app.core.dependencies import get_travel_service
from app.core.logger import get_logger
from app.core.response import success_response

logger = get_logger(__name__)
router = APIRouter(
    prefix="/travel",
    tags=["Travel"]
)


@router.get("/search-city")
async def search_city_api(
    query: str = Query(..., min_length=2),
    service: TravelService = Depends(get_travel_service)
):
    logger.info(f"Received city search request: query={query}")
    try:
        result = await service.search_cities(query)
        logger.info(
            f"City search successful for query={query} | Results={len(result)}"
        )
        return success_response(
            data=result,
            message="Cities fetched successfully"
        )
    except Exception:
        logger.error(
            f"Failed to fetch city suggestions for query={query}",
            exc_info=True
        )
        raise HTTPException(
            status_code=500,
            detail="Failed to fetch city suggestions"
        )


@router.get("/city/{city}", response_model=TripResponse)
async def get_city(
    city: str,
    service: TravelService = Depends(get_travel_service)
):
    logger.info(f"Received city details request: city={city}")
    try:
        result = await service.get_city_details(city)
        logger.info(f"City details fetched successfully for city={city}")
        return success_response(
            data=result,
            message="City details fetched successfully"
        )
    except ValueError:
        logger.warning(f"City not found: city={city}")
        raise HTTPException(
            status_code=404,
            detail="City not found"
        )
    except Exception:
        logger.error(
            f"Failed to fetch city details for city={city}",
            exc_info=True
        )
        raise HTTPException(
            status_code=500,
            detail="Something went wrong"
        )

@router.get("/search")
async def smart_search(
    query: str = Query(..., min_length=2),
    service: TravelService = Depends(get_travel_service)
):
    logger.info(f"Received smart search request: query={query}")
    try:
        result = await service.smart_search(query)
        logger.info(f"Smart search successful for query={query}")
        return success_response(
            data=result,
            message="Search completed successfully"
        )
    except Exception:
        logger.error(
            f"Smart search failed for query={query}",
            exc_info=True
        )
        raise HTTPException(
            status_code=500,
            detail="Search failed"
        )