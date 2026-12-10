
import pytest
from pydantic import ValidationError

from reliability_control_plane.schemas import ServiceCreate


def test_valid_service_can_be_created():
    service = ServiceCreate(
        service_id="payment-service",
        name="Payment Service",
        owner_team="Payments Engineering",
        environment="production",
        criticality="high",
    )

    assert service.service_id == "payment-service"
    assert service.environment == "production"
    assert service.criticality == "high"
    assert service.dependencies == []


def test_invalid_service_id_is_rejected():
    with pytest.raises(ValidationError):
        ServiceCreate(
            service_id="Payment Service",
            name="Payment Service",
            owner_team="Payments Engineering",
        )


def test_invalid_environment_is_rejected():
    with pytest.raises(ValidationError):
        ServiceCreate(
            service_id="payment-service",
            name="Payment Service",
            owner_team="Payments Engineering",
            environment="prod",
        )
