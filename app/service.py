from collections import defaultdict
from datetime import datetime, timedelta
from typing import Callable

from app.depot import Depot
from app.modeles import CancellationResponse, Departure, Reservation, ReservationResponse


MESSAGES = {
    "INVALID_REQUEST": "La requête est invalide.",
    "STUDENT_NOT_ELIGIBLE": "Seul un étudiant inscrit pour l'année universitaire en cours peut réserver.",
    "STUDENT_SUSPENDED": "Votre suspension de réservation est active.",
    "RESERVATION_WINDOW_NOT_OPEN": "La période de réservation n'est pas encore ouverte.",
    "RESERVATION_WINDOW_CLOSED": "La période de réservation est fermée.",
    "RESERVATION_ALREADY_EXISTS": "Une réservation active existe déjà pour ce départ.",
    "DAILY_DIRECTION_LIMIT_REACHED": "La limite d'une réservation active par direction et par jour est atteinte.",
    "DEPARTURE_CANCELLED": "Ce départ est annulé et n'accepte plus de réservation.",
    "DEPARTURE_FULL": "Le départ a atteint sa capacité de 50 places.",
    "NO_AVAILABLE_SEAT": "Aucune place applicable n'est disponible.",
    "RESERVATION_NOT_FOUND": "La réservation demandée est introuvable.",
    "RESERVATION_NOT_BELONGING_TO_STUDENT": "Cette réservation n'appartient pas à l'étudiant connecté.",
    "RESERVATION_ALREADY_CANCELLED": "Cette réservation est déjà annulée.",
    "CANCELLATION_WINDOW_CLOSED": "La période d'annulation est fermée.",
    "DECISION_REQUIRED": "Le traitement des réservations d'un départ annulé reste à préciser (OUV-04).",
}


class ErreurMetier(Exception):
    def __init__(self, status_code: int, code: str) -> None:
        self.status_code = status_code
        self.code = code
        self.message = MESSAGES[code]
        super().__init__(self.message)


class RegleNonRespectee(ErreurMetier):
    def __init__(self, code: str) -> None:
        super().__init__(400, code)


class Conflit(ErreurMetier):
    def __init__(self, code: str) -> None:
        super().__init__(409, code)


class ServiceReservation:
    def __init__(self, depot: Depot, horloge: Callable[[], datetime] | None = None) -> None:
        self.depot = depot
        self.horloge = horloge or datetime.now

    def reserver(
        self,
        departure_id: str,
        student_id: str,
        beneficiary_id: str | None = None,
    ) -> ReservationResponse:
        if beneficiary_id is not None and beneficiary_id != student_id:
            raise RegleNonRespectee("INVALID_REQUEST")

        with self.depot.operation_atomique():
            student = self.depot.etudiants.get(student_id)
            departure = self.depot.depart(departure_id)
            if departure is None:
                raise RegleNonRespectee("INVALID_REQUEST")

            if student is None or not student.inscrit:
                raise RegleNonRespectee("STUDENT_NOT_ELIGIBLE")

            maintenant = self.horloge()
            if self._suspension_active(student_id, maintenant):
                raise Conflit("STUDENT_SUSPENDED")

            ouverture = departure.departure_at - timedelta(hours=48)
            fermeture = departure.departure_at - timedelta(hours=1)
            if maintenant < ouverture:
                raise Conflit("RESERVATION_WINDOW_NOT_OPEN")
            if maintenant > fermeture:
                raise RegleNonRespectee("RESERVATION_WINDOW_CLOSED")

            actives = self.depot.reservations_actives(departure_id)
            if any(reservation.student_id == student_id for reservation in actives):
                raise Conflit("RESERVATION_ALREADY_EXISTS")

            if self._limite_journaliere_atteinte(student_id, departure):
                raise Conflit("DAILY_DIRECTION_LIMIT_REACHED")

            if departure.status == "ANNULE":
                raise Conflit("DEPARTURE_CANCELLED")

            if len(actives) >= 50:
                raise Conflit("DEPARTURE_FULL")

            place_type = self._attribuer_place(departure, student.mobilite_reduite, maintenant)
            reservation = self.depot.enregistrer_reservation(student_id, departure_id, place_type)
            return self._reservation_response(reservation, departure)

    def annuler(self, reservation_id: str, student_id: str) -> CancellationResponse:
        with self.depot.operation_atomique():
            reservation = self.depot.reservation(reservation_id)
            if reservation is None:
                raise RegleNonRespectee("RESERVATION_NOT_FOUND")
            if reservation.student_id != student_id:
                raise RegleNonRespectee("RESERVATION_NOT_BELONGING_TO_STUDENT")
            if reservation.status == "ANNULEE":
                raise Conflit("RESERVATION_ALREADY_CANCELLED")

            departure = self.depot.depart(reservation.departure_id)
            if departure is None:
                raise RegleNonRespectee("RESERVATION_NOT_FOUND")
            if departure.status == "ANNULE":
                raise ErreurMetier(501, "DECISION_REQUIRED")

            maintenant = self.horloge()
            if maintenant > departure.departure_at - timedelta(hours=1):
                raise RegleNonRespectee("CANCELLATION_WINDOW_CLOSED")

            reservation.status = "ANNULEE"
            reservation.cancelled_at = maintenant

            if (
                reservation.place_type == "PROTEGEE"
                and maintenant < departure.departure_at - timedelta(hours=2)
            ):
                candidats = [
                    autre
                    for autre in self.depot.reservations_actives(departure.id)
                    if autre.place_type == "ORDINAIRE"
                ]
                if len(candidats) == 1:
                    candidats[0].place_type = "PROTEGEE"

            return CancellationResponse(
                reservation_id=reservation.id,
                student_id=reservation.student_id,
                departure_id=reservation.departure_id,
                status="ANNULEE",
                place_type=reservation.place_type,
                cancelled_at=maintenant,
            )

    def _suspension_active(self, student_id: str, maintenant: datetime) -> bool:
        absences_par_mois: dict[tuple[int, int], list[datetime]] = defaultdict(list)
        for absence in self.depot.absences(student_id):
            absences_par_mois[(absence.year, absence.month)].append(absence)

        suspensions = []
        for absences in absences_par_mois.values():
            absences.sort()
            if len(absences) >= 3:
                suspensions.append(absences[-1] + timedelta(days=7))
        return any(maintenant < fin for fin in suspensions)

    def _limite_journaliere_atteinte(self, student_id: str, departure: Departure) -> bool:
        for reservation in self.depot.reservations_etudiant(student_id):
            autre_depart = self.depot.depart(reservation.departure_id)
            if (
                autre_depart is not None
                and autre_depart.departure_at.date() == departure.departure_at.date()
                and autre_depart.direction == departure.direction
            ):
                return True
        return False

    def _attribuer_place(
        self, departure: Departure, mobilite_reduite: bool, maintenant: datetime
    ) -> str:
        actives = self.depot.reservations_actives(departure.id)
        proteges = sum(reservation.place_type == "PROTEGEE" for reservation in actives)
        ordinaires = sum(reservation.place_type == "ORDINAIRE" for reservation in actives)

        if mobilite_reduite and proteges < 5:
            return "PROTEGEE"
        if ordinaires < 45:
            return "ORDINAIRE"
        if maintenant >= departure.departure_at - timedelta(hours=2) and proteges < 5:
            return "PROTEGEE"
        raise Conflit("NO_AVAILABLE_SEAT")

    @staticmethod
    def _reservation_response(
        reservation: Reservation, departure: Departure
    ) -> ReservationResponse:
        return ReservationResponse(
            reservation_id=reservation.id,
            student_id=reservation.student_id,
            departure_id=reservation.departure_id,
            direction=departure.direction,
            status=reservation.status,
            place_type=reservation.place_type,
            departure_date_time=departure.departure_at,
        )
