from fastapi import FastAPI
from app.routers.travel_router import router
from app.core.http_client import client

app = FastAPI(
    title="TripPlanner API",
    version="1.0.0"
)
app.include_router(router)

@app.get("/health", tags=["Health"])
async def health():
    return {"status": "ok"}

@app.on_event("shutdown")
async def shutdown():
    if client:
        await client.aclose()