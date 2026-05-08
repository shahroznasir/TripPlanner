from fastapi import FastAPI
from app.routers.travel_router import router
from app.core.http_client import client
from app.core.logger import get_logger
import time

logger = get_logger("app")

app = FastAPI(
    debug=True,
    title="TripPlanner API",
    version="1.0.0"
)

API_PREFIX = "/api/v1"
app.include_router(router, prefix=API_PREFIX)

@app.middleware("http")
async def log_requests(request, call_next):
    start_time = time.time()
    logger.info(f"Request started: {request.method} {request.url}")
    response = await call_next(request)
    duration = time.time() - start_time
    logger.info(
        f"Request completed: {request.method} {request.url} | "
        f"Status: {response.status_code} | "
        f"Time: {duration:.2f}s"
    )
    return response

@app.get("/health", tags=["Health"])
async def health():
    return {"status": "ok"}

@app.on_event("shutdown")
async def shutdown():
    if client:
        logger.info("Closing HTTP client")
        await client.aclose()