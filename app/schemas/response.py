from pydantic import BaseModel
from typing import List

class WeatherResponse(BaseModel):
    avg_temp: float
    rain_probability: int

class CostResponse(BaseModel):
    flight: int
    hotel: int
    daily_expense: int
    total: int

class CountryResponse(BaseModel):
    currency: str
    region: str

class AnalysisResponse(BaseModel):
    score: int
    rating: str

class TripResponse(BaseModel):
    destination: str
    weather: WeatherResponse
    cost: CostResponse
    country_info: CountryResponse
    analysis: AnalysisResponse