from contextlib import contextmanager
from datetime import datetime
from threading import RLock
from typing import Iterator
from uuid import uuid4

from app.modeles import Departure, Reservation, Student


class Depot:
    """Dépôt mémoire pour le prototype TP4; chaque opération critique est sérialisée."""

    def __init__(self) -> None:
        self.etudiants: dict[str, Student] = {}
        self.departs: dict[str, Departure] = {}
        self.reservations: dict[str, Reservation] = {}
        self._absences: dict[str, list[datetime]] = {}
        self._lock = RLock()

    @contextmanager
    def operation_atomique(self) -> Iterator[None]:
        with self._lock:
            yield

    def ajouter_etudiant(self, etudiant: Student) -> None:
        with self._lock:
            self.etudiants[etudiant.id] = etudiant

    def ajouter_depart(self, depart: Departure) -> None:
        with self._lock:
            self.departs[depart.id] = depart

    def ajouter_absence(self, student_id: str, instant: datetime) -> None:
        with self._lock:
            self._absences.setdefault(student_id, []).append(instant)

    def ajouter_reservation(self, reservation: Reservation) -> None:
        with self._lock:
            self.reservations[reservation.id] = reservation

    def absences(self, student_id: str) -> list[datetime]:
        with self._lock:
            return list(self._absences.get(student_id, []))

    def depart(self, departure_id: str) -> Departure | None:
        with self._lock:
            return self.departs.get(departure_id)

    def reservation(self, reservation_id: str) -> Reservation | None:
        with self._lock:
            return self.reservations.get(reservation_id)

    def reservations_actives(self, departure_id: str) -> list[Reservation]:
        with self._lock:
            return [
                reservation
                for reservation in self.reservations.values()
                if reservation.departure_id == departure_id and reservation.status == "ACTIVE"
            ]

    def reservations_etudiant(self, student_id: str) -> list[Reservation]:
        with self._lock:
            return [
                reservation
                for reservation in self.reservations.values()
                if reservation.student_id == student_id and reservation.status == "ACTIVE"
            ]

    def enregistrer_reservation(
        self, student_id: str, departure_id: str, place_type: str
    ) -> Reservation:
        reservation = Reservation(
            id=f"RES-{uuid4().hex[:12].upper()}",
            student_id=student_id,
            departure_id=departure_id,
            place_type=place_type,
        )
        with self._lock:
            self.reservations[reservation.id] = reservation
        return reservation
