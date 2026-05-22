import time

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.routes import health
from app.api.routes.v1 import router as v1_router
from app.core.logging import configure_logging, get_logger
from app.core.settings import get_settings

settings = get_settings()

configure_logging(settings)

logger = get_logger("api")

app = FastAPI(
    title="PromptCompiler API",
    version="0.1.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_allow_origins_list,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Routers
app.include_router(health.router)
app.include_router(v1_router)


@app.on_event("startup")
def on_startup() -> None:
    logger.info(
        "startup",
        extra={
            "service": settings.service_name,
            "environment": settings.environment,
        },
    )


@app.middleware("http")
async def request_logging_middleware(request, call_next):
    start_time = time.perf_counter()

    response = await call_next(request)

    duration_ms = (time.perf_counter() - start_time) * 1000

    logger.info(
        "request.completed",
        extra={
            "method": request.method,
            "path": request.url.path,
            "status_code": response.status_code,
            "duration_ms": round(duration_ms, 2),
            "client": request.client.host if request.client else None,
        },
    )

    return response
