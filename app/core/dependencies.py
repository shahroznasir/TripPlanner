from app.services.travel_service import TravelService

def get_travel_service() -> TravelService:
    return TravelService()