
from fastapi import FastAPI, HTTPException, status

from reliability_control_plane.schemas import ServiceCreate


app = FastAPI(
    title="Reliability Control Plane",
    description="Engineering intelligence for reliable software delivery.",
    version="0.1.0",
)

# Temporary in-memory service registry.
# We will replace this with PostgreSQL later.
services: dict[str, ServiceCreate] = {}


@app.get("/health", tags=["Health"])
def health_check():
    return {
        "status": "healthy",
        "service": "reliability-control-plane",
        "version": "0.1.0",
    }


@app.post(
    "/api/v1/services",
    response_model=ServiceCreate,
    status_code=status.HTTP_201_CREATED,
    tags=["Services"],
)
def create_service(service: ServiceCreate):
    # Prevent duplicate service registrations.
    if service.service_id in services:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=f"Service '{service.service_id}' already exists.",
        )

    # Store the service.
    services[service.service_id] = service

    return service


@app.get(
    "/api/v1/services",
    response_model=list[ServiceCreate],
    tags=["Services"],
)
def list_services():
    """Return all registered services."""
    return list(services.values())


@app.get(
    "/api/v1/services/{service_id}",
    response_model=ServiceCreate,
    tags=["Services"],
)
def get_service(service_id: str):
    """Return a service using its unique ID."""

    service = services.get(service_id)

    if service is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Service '{service_id}' not found.",
        )

    return service
