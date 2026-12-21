"""Un test Service et un test HTTP pour chaque exemple de US-01."""

from dataclasses import dataclass
from datetime import datetime, timedelta

import pytest

from app.modeles import Departure, Reservation, Student
from app.service import ErreurMetier, MESSAGES
from conftest import ContexteTest


@dataclass(frozen=True)
class Exemple:
    identifiant: str
    decision: str
    code: str | None
    statut_http: int
    type_place: str | None = None
    operation: str = "reserver"


EXEMPLES = [
    Exemple("E01-etudiant-admissible", "accepter", None, 201, "ORDINAIRE"),
    Exemple("E02-etudiant-non-inscrit", "refuser", "STUDENT_NOT_ELIGIBLE", 400),
    Exemple("E03-borne-h48-incluse", "accepter", None, 201, "ORDINAIRE"),
    Exemple("E04-avant-h48", "refuser", "RESERVATION_WINDOW_NOT_OPEN", 409),
    Exemple("E05-borne-h1-incluse", "accepter", None, 201, "ORDINAIRE"),
    Exemple("E06-apres-h1", "refuser", "RESERVATION_WINDOW_CLOSED", 400),
    Exemple("E07-cinquantieme-place", "accepter", None, 201, "ORDINAIRE"),
    Exemple("E08-capacite-atteinte", "refuser", "DEPARTURE_FULL", 409),
    Exemple("E09-autre-sens-le-meme-jour", "accepter", None, 201, "ORDINAIRE"),
    Exemple("E10-meme-sens-le-meme-jour", "refuser", "DAILY_DIRECTION_LIMIT_REACHED", 409),
    Exemple("E11-ancienne-reservation-annulee", "accepter", None, 201, "ORDINAIRE"),
    Exemple("E12-pmr-place-protegee", "accepter", None, 201, "PROTEGEE"),
    Exemple("E13-place-protegee-fermee-aux-autres", "refuser", "NO_AVAILABLE_SEAT", 409),
    Exemple("E14-pmr-place-ordinaire", "accepter", None, 201, "ORDINAIRE"),
    Exemple("E15-borne-h2-incluse", "accepter", None, 201, "PROTEGEE"),
    Exemple("E16-place-protegee-liberee-a-tous", "accepter", None, 201, "PROTEGEE"),
    Exemple("E17-annulation-place-protegee", "accepter", None, 200, "PROTEGEE", "annuler"),
    Exemple("E18-suspension-active", "refuser", "STUDENT_SUSPENDED", 409),
    Exemple("E19-fin-de-suspension", "accepter", None, 201, "ORDINAIRE"),
    Exemple("E20-compteur-mensuel-reinitialise", "accepter", None, 201, "ORDINAIRE"),
    Exemple("E21-absence-redemarre-suspension", "refuser", "STUDENT_SUSPENDED", 409),
    Exemple("E22-annulation-a-h1", "accepter", None, 200, "ORDINAIRE", "annuler"),
    Exemple("E23-annulation-apres-h1", "refuser", "CANCELLATION_WINDOW_CLOSED", 400, operation="annuler"),
    Exemple("E24-reserver-pour-autrui", "refuser", "INVALID_REQUEST", 400),
]


def _ajouter_etudiant(contexte: ContexteTest, identifiant: str, *, inscrit: bool = True, pmr: bool = False) -> None:
    contexte.depot.ajouter_etudiant(Student(identifiant, inscrit, pmr))


def _ajouter_depart(contexte: ContexteTest, identifiant: str, date_heure: datetime, sens: str = "VERS_CAMPUS") -> None:
    contexte.depot.ajouter_depart(Departure(identifiant, date_heure, sens))


def _occuper(contexte: ContexteTest, depart_id: str, nombre: int, type_place: str, prefixe: str) -> None:
    for index in range(nombre):
        student_id = f"{prefixe}-ETU-{index}"
        _ajouter_etudiant(contexte, student_id, pmr=type_place == "PROTEGEE")
        contexte.depot.ajouter_reservation(
            Reservation(f"{prefixe}-RES-{index}", student_id, depart_id, type_place)
        )


def preparer_exemple(contexte: ContexteTest, exemple: Exemple) -> tuple[str, str, str | None, dict | None]:
    identifiant = exemple.identifiant
    instant = contexte.horloge.instant
    depart = instant + timedelta(hours=24)
    sens = "VERS_CAMPUS"
    student_id = "ETU-APPELANT"
    corps = None
    _ajouter_etudiant(contexte, student_id)

    if identifiant == "E02-etudiant-non-inscrit":
        contexte.depot.ajouter_etudiant(Student(student_id, False, False))
    elif identifiant == "E03-borne-h48-incluse":
        depart = instant + timedelta(hours=48)
    elif identifiant == "E04-avant-h48":
        depart = instant + timedelta(hours=48, minutes=1)
    elif identifiant == "E05-borne-h1-incluse":
        depart = instant + timedelta(hours=1)
    elif identifiant == "E06-apres-h1":
        depart = instant + timedelta(minutes=59)
    elif identifiant in ("E07-cinquantieme-place", "E08-capacite-atteinte"):
        depart_id = "DEP-PRINCIPAL"
        _ajouter_depart(contexte, depart_id, depart)
        ordinaires = 44 if identifiant.startswith("E07") else 45
        _occuper(contexte, depart_id, ordinaires, "ORDINAIRE", identifiant)
        _occuper(contexte, depart_id, 5, "PROTEGEE", f"{identifiant}-PMR")
        return depart_id, student_id, None, corps
    elif identifiant == "E09-autre-sens-le-meme-jour":
        sens = "VERS_CENTRE_VILLE"
        autre = Departure("DEP-AUTRE-SENS", depart, "VERS_CAMPUS")
        contexte.depot.ajouter_depart(autre)
        contexte.depot.ajouter_etudiant(Student(student_id, True, False))
        contexte.depot.ajouter_reservation(
            Reservation("RES-AUTRE-SENS", student_id, autre.id, "ORDINAIRE")
        )
    elif identifiant in ("E10-meme-sens-le-meme-jour", "E11-ancienne-reservation-annulee"):
        contexte.depot.ajouter_depart(Departure("DEP-ANCIEN", depart, "VERS_CAMPUS"))
        contexte.depot.ajouter_reservation(
            Reservation(
                "RES-MEME-SENS",
                student_id,
                "DEP-ANCIEN",
                "ORDINAIRE",
                status="ANNULEE" if identifiant.startswith("E11") else "ACTIVE",
            )
        )
    elif identifiant in (
        "E12-pmr-place-protegee",
        "E13-place-protegee-fermee-aux-autres",
        "E14-pmr-place-ordinaire",
        "E15-borne-h2-incluse",
        "E16-place-protegee-liberee-a-tous",
    ):
        depart = instant + timedelta(
            hours=2 if identifiant.startswith("E15") else 3
            if identifiant.startswith(("E12", "E13", "E14"))
            else 1,
            minutes=59 if identifiant.startswith("E16") else 0,
        )
        _ajouter_depart(contexte, "DEP-PRINCIPAL", depart)
        if identifiant.startswith("E12") or identifiant.startswith("E14"):
            contexte.depot.etudiants[student_id] = Student(student_id, True, True)
        if identifiant.startswith("E13") or identifiant.startswith("E14"):
            _occuper(
                contexte,
                "DEP-PRINCIPAL",
                45 if identifiant.startswith("E13") else 5,
                "ORDINAIRE" if identifiant.startswith("E13") else "PROTEGEE",
                identifiant,
            )
        elif identifiant.startswith("E15") or identifiant.startswith("E16"):
            _occuper(contexte, "DEP-PRINCIPAL", 45, "ORDINAIRE", identifiant)
    elif identifiant == "E17-annulation-place-protegee":
        depart = instant + timedelta(hours=3)
        contexte.depot.etudiants[student_id] = Student(student_id, True, True)
        _ajouter_depart(contexte, "DEP-PRINCIPAL", depart)
        contexte.depot.ajouter_reservation(
            Reservation("RES-PROTEGEE", student_id, "DEP-PRINCIPAL", "PROTEGEE")
        )
        _ajouter_etudiant(contexte, "ETU-OCCUPANT")
        contexte.depot.ajouter_reservation(
            Reservation("RES-ORDINAIRE", "ETU-OCCUPANT", "DEP-PRINCIPAL", "ORDINAIRE")
        )
        return "DEP-PRINCIPAL", student_id, "RES-PROTEGEE", corps
    elif identifiant in ("E18-suspension-active", "E19-fin-de-suspension"):
        instant = datetime.fromisoformat("2026-03-18T08:00:00") if identifiant.startswith("E18") else datetime.fromisoformat("2026-03-19T08:00:00")
        contexte.horloge.instant = instant
        depart = instant + timedelta(hours=24)
        for day in (10, 11, 12):
            contexte.depot.ajouter_absence(student_id, datetime(2026, 3, day, 8))
    elif identifiant == "E20-compteur-mensuel-reinitialise":
        instant = datetime.fromisoformat("2026-04-01T08:00:00")
        contexte.horloge.instant = instant
        depart = instant + timedelta(hours=24)
        for day in (1, 10, 20):
            contexte.depot.ajouter_absence(student_id, datetime(2026, 3, day, 8))
    elif identifiant == "E21-absence-redemarre-suspension":
        instant = datetime.fromisoformat("2026-03-20T08:00:00")
        contexte.horloge.instant = instant
        depart = instant + timedelta(hours=24)
        for day in (10, 11, 12, 15):
            contexte.depot.ajouter_absence(student_id, datetime(2026, 3, day, 8))
    elif identifiant in ("E22-annulation-a-h1", "E23-annulation-apres-h1"):
        depart = instant + (
            timedelta(hours=1) if identifiant.startswith("E22") else timedelta(minutes=59)
        )
        _ajouter_depart(contexte, "DEP-PRINCIPAL", depart)
        contexte.depot.ajouter_reservation(
            Reservation("RES-ANNULATION", student_id, "DEP-PRINCIPAL", "ORDINAIRE")
        )
        return "DEP-PRINCIPAL", student_id, "RES-ANNULATION", corps
    elif identifiant == "E24-reserver-pour-autrui":
        corps = {"studentId": "ETU-AUTRE"}

    if "DEP-PRINCIPAL" not in contexte.depot.departs:
        _ajouter_depart(contexte, "DEP-PRINCIPAL", depart, sens)
    return "DEP-PRINCIPAL", student_id, None, corps


def _executer_service(contexte: ContexteTest, exemple: Exemple, departure_id: str, student_id: str, reservation_id: str | None):
    try:
        if exemple.operation == "annuler":
            result = contexte.service.annuler(reservation_id, student_id)
        else:
            beneficiary_id = "ETU-AUTRE" if exemple.identifiant == "E24-reserver-pour-autrui" else None
            result = contexte.service.reserver(departure_id, student_id, beneficiary_id)
        return 200 if exemple.operation == "annuler" else 201, result, None
    except ErreurMetier as error:
        return error.status_code, None, error


@pytest.mark.parametrize("exemple", EXEMPLES, ids=lambda exemple: exemple.identifiant)
def test_service_pour_chaque_exemple(contexte, exemple: Exemple):
    departure_id, student_id, reservation_id, _ = preparer_exemple(contexte, exemple)
    status, result, error = _executer_service(contexte, exemple, departure_id, student_id, reservation_id)

    assert status == exemple.statut_http
    if exemple.decision == "accepter":
        assert error is None
        assert result.place_type == exemple.type_place
    else:
        assert error is not None
        assert error.code == exemple.code
        assert error.message == MESSAGES[exemple.code]
    if exemple.identifiant == "E17-annulation-place-protegee":
        assert contexte.depot.reservation("RES-ORDINAIRE").place_type == "PROTEGEE"


@pytest.mark.parametrize("exemple", EXEMPLES, ids=lambda exemple: exemple.identifiant)
def test_api_pour_chaque_exemple(contexte, exemple: Exemple):
    departure_id, student_id, reservation_id, corps = preparer_exemple(contexte, exemple)
    headers = {"X-Student-ID": student_id}

    if exemple.operation == "annuler":
        response = contexte.client.post(
            f"/reservations/{reservation_id}/cancel", headers=headers
        )
    else:
        response = contexte.client.post(
            f"/departures/{departure_id}/reservations",
            headers=headers,
            json=corps,
        )

    assert response.status_code == exemple.statut_http
    data = response.json()
    if exemple.decision == "accepter":
        if exemple.operation == "annuler":
            assert set(data) == {
                "reservationId",
                "studentId",
                "departureId",
                "status",
                "placeType",
                "cancelledAt",
            }
            assert data["reservationId"] == reservation_id
            assert data["studentId"] == student_id
            assert data["departureId"] == departure_id
            assert data["status"] == "ANNULEE"
            assert data["cancelledAt"] == contexte.horloge.instant.isoformat()
        else:
            depart = contexte.depot.depart(departure_id)
            assert depart is not None
            assert set(data) == {
                "reservationId",
                "studentId",
                "departureId",
                "direction",
                "status",
                "placeType",
                "departureDateTime",
            }
            assert data["reservationId"]
            assert data["studentId"] == student_id
            assert data["departureId"] == departure_id
            assert data["direction"] == depart.direction
            assert data["status"] == "ACTIVE"
            assert data["departureDateTime"] == depart.departure_at.isoformat()
        assert data["placeType"] == exemple.type_place
    else:
        assert set(data) == {"code", "message"}
        assert data["code"] == exemple.code
        assert data["message"] == MESSAGES[exemple.code]
