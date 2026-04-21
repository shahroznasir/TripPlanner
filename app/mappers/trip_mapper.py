from app.schemas.response import (
    TripResponse,
    WeatherResponse,
    CostResponse,
    CountryResponse,
    AnalysisResponse
)

def map_to_trip_response(data: dict) -> TripResponse:
    return TripResponse(
        destination=data["destination"],
        weather=WeatherResponse(**data["weather"]),
        cost=CostResponse(**data["cost"]),
        country_info=CountryResponse(**data["country_info"]),
        analysis=AnalysisResponse(**data["analysis"])
    )