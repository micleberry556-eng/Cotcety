"""SotSet Social Network — FastAPI application entry point."""
from contextlib import asynccontextmanager
from collections.abc import AsyncIterator
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from prometheus_fastapi_instrumentator import Instrumentator
from backend.app.api.v1 import router as api_v1_router
from backend.app.core.config import settings

@asynccontextmanager
async def lifespan(_app: FastAPI) -> AsyncIterator[None]:
    yield

app = FastAPI(title=settings.app_name, description="Self-hosted social network platform",
              version="1.0.0", docs_url="/api/docs", redoc_url="/api/redoc", openapi_url="/api/openapi.json", lifespan=lifespan)
app.add_middleware(CORSMiddleware, allow_origins=[settings.app_url, "http://localhost:3000"],
                   allow_credentials=True, allow_methods=["*"], allow_headers=["*"])
Instrumentator().instrument(app).expose(app, endpoint="/metrics")
app.include_router(api_v1_router, prefix="/api/v1")

@app.get("/health")
async def health_check() -> dict[str, str]:
    return {"status": "ok"}
