
from typing import Literal

from pydantic import BaseModel, Field


class ServiceCreate(BaseModel):
    """Defines the data required to register a service."""

    service_id: str = Field(
        min_length=3,
        max_length=50,
        pattern=r"^[a-z0-9]+(?:-[a-z0-9]+)*$",
        description="Unique lowercase service identifier",
    )

    name: str = Field(
        min_length=2,
        max_length=100,
    )

    description: str | None = Field(
        default=None,
        max_length=500,
    )

    owner_team: str = Field(
        min_length=2,
        max_length=80,
    )

    environment: Literal[
        "development",
        "staging",
        "production",
    ] = "development"

    criticality: Literal[
        "low",
        "medium",
        "high",
        "critical",
    ] = "medium"

    dependencies: list[str] = Field(
        default_factory=list,
    )
