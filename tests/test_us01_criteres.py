from datetime import datetime, timedelta

import pytest

from app.modeles import Departure, Reservation, Student
from app.service import MESSAGES


def _preparer(contexte, departure_at: datetime, *, direction: str = "VERS_CAMPUS") -> str:
    contexte.depot.ajouter_etudiant(Student("ETU-001"))
    contexte.depot.ajouter_depart(Departure("DEP-001", departure_at, direction))
    return "DEP-001"


def _ajouter_reservations(contexte, departure_id: str, nombre: int) -> None:
    for index in range(nombre):
        student_id = f"ETU-OCCUPE-{index}"
        contexte.depot.ajouter_etudiant(Student(student_id, mobilite_reduite=index >= 45))
        contexte.depot.ajouter_reservation(
            Reservation(
                f"RES-OCCUPE-{index}",
                student_id,
                departure_id,
                "PROTEGEE" if index >= 45 else "ORDINAIRE",
            )
        )


def test_us01_critere_1_reservation_pour_etudiant_du_contexte(contexte):
    depart = contexte.horloge.instant + timedelta(hours=24)
    departure_id = _preparer(contexte, depart)

    response = contexte.client.post(
        f"/departures/{departure_id}/reservations",
        headers={"X-Student-ID": "ETU-001"},
    )

    assert response.status_code == 201
    assert response.json() == {
        "reservationId": response.json()["reservationId"],
        "studentId": "ETU-001",
        "departureId": departure_id,
        "direction": "VERS_CAMPUS",
        "status": "ACTIVE",
        "placeType": "ORDINAIRE",
        "departureDateTime": depart.isoformat(),
    }


def test_us01_critere_1_refuse_un_beneficiaire_different(contexte):
    departure_id = _preparer(contexte, contexte.horloge.instant + timedelta(hours=24))

    response = contexte.client.post(
        f"/departures/{departure_id}/reservations",
        headers={"X-Student-ID": "ETU-001"},
        json={"studentId": "ETU-002"},
    )

    assert response.status_code == 400
    assert response.json() == {
        "code": "INVALID_REQUEST",
        "message": MESSAGES["INVALID_REQUEST"],
    }


@pytest.mark.parametrize(
    "offset,description",
    [(timedelta(hours=48), "H-48"), (timedelta(hours=1), "H-1")],
    ids=["ouverture-incluse", "fermeture-incluse"],
)
def test_us01_critere_2_bornes_incluses(contexte, offset, description):
    departure_id = _preparer(contexte, contexte.horloge.instant + offset)

    response = contexte.client.post(
        f"/departures/{departure_id}/reservations",
        headers={"X-Student-ID": "ETU-001"},
    )

    assert response.status_code == 201, description


@pytest.mark.parametrize(
    "cas",
    ["capacite", "direction-jour", "suspension"],
)
def test_us01_critere_3_refus_des_limites_metier(contexte, cas):
    depart = contexte.horloge.instant + timedelta(hours=24)
    departure_id = _preparer(contexte, depart)
    code_attendu = {
        "capacite": "DEPARTURE_FULL",
        "direction-jour": "DAILY_DIRECTION_LIMIT_REACHED",
        "suspension": "STUDENT_SUSPENDED",
    }[cas]

    if cas == "capacite":
        _ajouter_reservations(contexte, departure_id, 50)
    elif cas == "direction-jour":
        contexte.depot.ajouter_depart(Departure("DEP-ANCIEN", depart, "VERS_CAMPUS"))
        contexte.depot.ajouter_reservation(
            Reservation("RES-ANCIEN", "ETU-001", "DEP-ANCIEN", "ORDINAIRE")
        )
    else:
        for day in (10, 11, 12):
            contexte.depot.ajouter_absence("ETU-001", datetime(2026, 3, day, 8))

    response = contexte.client.post(
        f"/departures/{departure_id}/reservations",
        headers={"X-Student-ID": "ETU-001"},
    )

    assert response.status_code == 409
    assert response.json() == {"code": code_attendu, "message": MESSAGES[code_attendu]}


def test_us01_critere_4_pmr_recoit_dabord_une_place_protegee(contexte):
    depart = contexte.horloge.instant + timedelta(hours=3)
    contexte.depot.ajouter_etudiant(Student("ETU-PMR", mobilite_reduite=True))
    contexte.depot.ajouter_depart(Departure("DEP-PMR", depart, "VERS_CAMPUS"))

    response = contexte.client.post(
        "/departures/DEP-PMR/reservations",
        headers={"X-Student-ID": "ETU-PMR"},
    )

    assert response.status_code == 201
    assert response.json()["placeType"] == "PROTEGEE"


def test_us01_critere_5_places_protegees_ouvertes_a_h2(contexte):
    depart = contexte.horloge.instant + timedelta(hours=2)
    departure_id = _preparer(contexte, depart)
    _ajouter_reservations(contexte, departure_id, 45)

    response = contexte.client.post(
        f"/departures/{departure_id}/reservations",
        headers={"X-Student-ID": "ETU-001"},
    )

    assert response.status_code == 201
    assert response.json()["placeType"] == "PROTEGEE"


def test_us01_critere_6_refus_ne_cree_pas_de_reservation(contexte):
    departure_id = _preparer(
        contexte, contexte.horloge.instant + timedelta(hours=24)
    )
    _ajouter_reservations(contexte, departure_id, 50)
    nombre_avant = len(contexte.depot.reservations_actives(departure_id))

    response = contexte.client.post(
        f"/departures/{departure_id}/reservations",
        headers={"X-Student-ID": "ETU-001"},
    )

    assert response.status_code == 409
    assert response.json()["code"] == "DEPARTURE_FULL"
    assert len(contexte.depot.reservations_actives(departure_id)) == nombre_avant


def test_us01_contrat_openapi_expose_la_route_et_ses_statuts(contexte):
    contrat = contexte.client.get("/openapi.json").json()
    operation = contrat["paths"]["/departures/{departureId}/reservations"]["post"]
    cancellation = contrat["paths"]["/reservations/{reservationId}/cancel"]["post"]

    assert "requestBody" not in operation
    assert set(operation["responses"]) >= {"201", "400", "409"}
    assert "501" in cancellation["responses"]
    schemas = contrat["components"]["schemas"]
    assert set(schemas["ReservationResponse"]["required"]) == {
        "reservationId",
        "studentId",
        "departureId",
        "direction",
        "status",
        "placeType",
        "departureDateTime",
    }
    assert set(schemas["CancellationResponse"]["required"]) == {
        "reservationId",
        "studentId",
        "departureId",
        "status",
        "placeType",
        "cancelledAt",
    }
    assert set(schemas["ApiError"]["required"]) == {"code", "message"}
