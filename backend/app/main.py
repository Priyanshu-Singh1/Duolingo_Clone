import time
from fastapi import FastAPI, Request, Response
from fastapi.middleware.cors import CORSMiddleware

from .database import Base, engine
from .routers.routes import router

# Prometheus Telemetry Setup
try:
    from prometheus_client import (
        Counter,
        Histogram,
        Gauge,
        generate_latest,
        CONTENT_TYPE_LATEST,
    )
    PROMETHEUS_AVAILABLE = True
    REQUEST_COUNT = Counter(
        "duolingo_http_requests_total",
        "Total HTTP requests received by endpoint and status code",
        ["method", "endpoint", "http_status"],
    )
    REQUEST_LATENCY = Histogram(
        "duolingo_http_request_duration_seconds",
        "HTTP request latency in seconds",
        ["method", "endpoint"],
        buckets=(0.005, 0.01, 0.025, 0.05, 0.1, 0.25, 0.5, 1.0, 2.5, 5.0, 10.0),
    )
    ACTIVE_USERS_GAUGE = Gauge(
        "duolingo_active_users_total",
        "Current number of registered learners in system",
    )
except ImportError:
    PROMETHEUS_AVAILABLE = False

# Create tables on startup
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Duolingo Clone API",
    description="Backend API for the Duolingo Clone application with Prometheus Telemetry",
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:3000",
        "http://127.0.0.1:3000",
        "http://localhost:3001",
        "https://duolingo-clone-rouge-three.vercel.app",
        "*",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.middleware("http")
async def monitor_requests(request: Request, call_next):
    """Intercept requests to record Prometheus metrics and latency."""
    if not PROMETHEUS_AVAILABLE or request.url.path == "/metrics":
        return await call_next(request)

    start_time = time.time()
    response = await call_next(request)
    duration = time.time() - start_time

    # Group parametrized endpoints to prevent cardinality explosion
    path = request.url.path
    if path.startswith("/api/skills/") and path.endswith("/lessons"):
        endpoint_label = "/api/skills/{id}/lessons"
    elif path.startswith("/api/courses/") and path.endswith("/path"):
        endpoint_label = "/api/courses/{id}/path"
    else:
        endpoint_label = path

    REQUEST_COUNT.labels(
        method=request.method,
        endpoint=endpoint_label,
        http_status=response.status_code,
    ).inc()

    REQUEST_LATENCY.labels(
        method=request.method,
        endpoint=endpoint_label,
    ).observe(duration)

    return response


app.include_router(router)


@app.get("/")
def root():
    return {"message": "Duolingo Clone API is running 🦉"}


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/metrics")
def metrics():
    """Prometheus telemetry scrape endpoint."""
    if not PROMETHEUS_AVAILABLE:
        return Response(content="# Prometheus client not installed\n", media_type="text/plain")
    return Response(content=generate_latest(), media_type=CONTENT_TYPE_LATEST)
