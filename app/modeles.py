from dataclasses import dataclass
from datetime import datetime
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field

Direction = Literal["VERS_CAMPUS", "VERS_CENTRE_VILLE"]
TypePlace = Literal["PROTEGEE", "ORDINAIRE"]
StatutReservation = Literal["ACTIVE", "ANNULEE"]


@dataclass
class Student:
    id: str
    inscrit: bool = True
    mobilite_reduite: bool = False


@dataclass
class Departure:
    id: str
    departure_at: datetime
    direction: Direction
    status: Literal["PLANIFIE", "ANNULE"] = "PLANIFIE"


@dataclass
class Reservation:
    id: str
    student_id: str
    departure_id: str
    place_type: TypePlace
    status: StatutReservation = "ACTIVE"
    cancelled_at: datetime | None = None


class ReservationResponse(BaseModel):
    model_config = ConfigDict(populate_by_name=True)

    reservation_id: str = Field(alias="reservationId")
    student_id: str = Field(alias="studentId")
    departure_id: str = Field(alias="departureId")
    direction: Direction
    status: StatutReservation
    place_type: TypePlace = Field(alias="placeType")
    departure_date_time: datetime = Field(alias="departureDateTime")


class CancellationResponse(BaseModel):
    model_config = ConfigDict(populate_by_name=True)

    reservation_id: str = Field(alias="reservationId")
    student_id: str = Field(alias="studentId")
    departure_id: str = Field(alias="departureId")
    status: Literal["ANNULEE"]
    place_type: TypePlace = Field(alias="placeType")
    cancelled_at: datetime = Field(alias="cancelledAt")


class ApiError(BaseModel):
    code: str
    message: str
