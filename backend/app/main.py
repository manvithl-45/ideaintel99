"""IDEAINTEL FastAPI application entry point."""

import logging
import time
from collections import defaultdict
from contextlib import asynccontextmanager
from typing import Dict, List

from fastapi import FastAPI, Request, status
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse

from .config import get_settings
from .database import init_db
from .routers.analysis import router as analysis_router

logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(name)s: %(message)s")
logger = logging.getLogger(__name__)

# Simple in-memory sliding-window rate limiter (per IP, 30 requests/minute for mutating routes)
_RATE_LIMIT_WINDOW = 60.0
_RATE_LIMIT_MAX = 30
_REQUEST_LOG: Dict[str, List[float]] = defaultdict(list)


@asynccontextmanager
async def lifespan(_app: FastAPI):
    db_ok = init_db()
    settings = get_settings()
    logger.info(
        "IDEAINTEL API started | DB=%s | LiveAI=%s | LiveSearch=%s",
        "connected" if db_ok else "unavailable",
        settings.has_live_ai,
        settings.has_live_search,
    )
    yield


def create_app() -> FastAPI:
    settings = get_settings()
    app = FastAPI(
        title=settings.app_name,
        version=settings.app_version,
        lifespan=lifespan,
    )

    app.add_middleware(
        CORSMiddleware,
        allow_origins=settings.cors_origin_list,
        allow_origin_regex=r"https?://(localhost|127\.0\.0\.1)(:\d+)?",
        allow_credentials=True,
        allow_methods=["GET", "POST", "OPTIONS"],
        allow_headers=["*"],
    )

    @app.middleware("http")
    async def rate_limit_middleware(request: Request, call_next):
        if request.method == "POST":
            client_ip = request.client.host if request.client else "unknown"
            now = time.time()
            timestamps = [t for t in _REQUEST_LOG[client_ip] if now - t < _RATE_LIMIT_WINDOW]
            if len(timestamps) >= _RATE_LIMIT_MAX:
                return JSONResponse(
                    status_code=status.HTTP_429_TOO_MANY_REQUESTS,
                    content={"detail": "Rate limit exceeded. Please wait a moment before submitting again."},
                )
            timestamps.append(now)
            _REQUEST_LOG[client_ip] = timestamps
        return await call_next(request)

    @app.exception_handler(Exception)
    async def safe_exception_handler(_request: Request, exc: Exception):
        logger.error("Unhandled error: %s", type(exc).__name__)
        return JSONResponse(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            content={"detail": "An internal error occurred. Please try again later."},
        )

    @app.get("/health")
    async def health_check():
        cfg = get_settings()
        return {
            "status": "ok",
            "service": cfg.app_name,
            "version": cfg.app_version,
            "live_ai_configured": cfg.has_live_ai,
            "live_search_configured": cfg.has_live_search,
            "mode": "live" if (cfg.has_live_ai and cfg.has_live_search) else "demo",
        }

    app.include_router(analysis_router)
    return app


app = create_app()
