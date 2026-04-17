from fastapi import FastAPI
from app.api.travel import router
from app.core.http_client import client

app = FastAPI()

app.include_router(router)


@app.get("/health")
async def health():
    return {"status": "ok"}


@app.on_event("shutdown")
async def shutdown():
    if client:
        await client.aclose()