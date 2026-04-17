from fastapi import APIRouter
from datetime import datetime

from app.schemas.travel import TravelRequest
from app.services.internal.planner_service import build_trip_plan

router = APIRouter()


@router.post("/plan-trip", tags=["Travel"])
async def plan_trip(data: TravelRequest):
    start = datetime.fromisoformat(data.start_date)
    end = datetime.fromisoformat(data.end_date)

    days = (end - start).days

    result = await build_trip_plan(
        city=data.city,
        days=days,
        budget=data.budget
    )

    return result