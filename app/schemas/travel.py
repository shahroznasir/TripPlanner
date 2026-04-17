from pydantic import BaseModel

class TravelRequest(BaseModel):
    city: str
    start_date: str
    end_date: str
    budget: float