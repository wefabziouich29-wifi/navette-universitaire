from dataclasses import dataclass
from datetime import datetime

import pytest
from fastapi.testclient import TestClient

from app.depot import Depot
from app.main import creer_app
from app.service import ServiceReservation


class Horloge:
    def __init__(self, instant: datetime) -> None:
        self.instant = instant

    def __call__(self) -> datetime:
        return self.instant


@dataclass
class ContexteTest:
    depot: Depot
    horloge: Horloge
    service: ServiceReservation
    client: TestClient


@pytest.fixture
def contexte() -> ContexteTest:
    instant = datetime.fromisoformat("2026-03-14T08:00:00")
    depot = Depot()
    horloge = Horloge(instant)
    service = ServiceReservation(depot, horloge)
    client = TestClient(
        creer_app(
            depot,
            horloge,
            resolve_student_id=lambda request: request.headers.get("X-Student-ID"),
        )
    )
    return ContexteTest(depot, horloge, service, client)
