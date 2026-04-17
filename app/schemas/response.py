from pydantic import BaseModel

class TravelResponse(BaseModel):
    destination: str
    budget_status: str