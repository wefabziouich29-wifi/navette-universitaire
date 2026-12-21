from concurrent.futures import ThreadPoolExecutor
from datetime import timedelta
from threading import Barrier

from app.modeles import Departure, Reservation, Student
from app.service import Conflit, ErreurMetier


def test_us01_refuse_un_doublon_actif(contexte):
    depart = contexte.horloge.instant + timedelta(hours=24)
    contexte.depot.ajouter_etudiant(Student("ETU-001"))
    contexte.depot.ajouter_depart(Departure("DEP-001", depart, "VERS_CAMPUS"))
    contexte.depot.ajouter_reservation(
        Reservation("RES-EXISTANTE", "ETU-001", "DEP-001", "ORDINAIRE")
    )

    try:
        contexte.service.reserver("DEP-001", "ETU-001")
    except Conflit as erreur:
        assert erreur.code == "RESERVATION_ALREADY_EXISTS"
    else:
        raise AssertionError("Une réservation active en double doit être refusée.")


def test_us01_refuse_un_depart_annule(contexte):
    depart = contexte.horloge.instant + timedelta(hours=24)
    contexte.depot.ajouter_etudiant(Student("ETU-001"))
    contexte.depot.ajouter_depart(Departure("DEP-ANNULE", depart, "VERS_CAMPUS", "ANNULE"))

    try:
        contexte.service.reserver("DEP-ANNULE", "ETU-001")
    except Conflit as erreur:
        assert erreur.code == "DEPARTURE_CANCELLED"
    else:
        raise AssertionError("Un départ annulé ne doit pas accepter de réservation.")


def test_us03_ne_devine_pas_le_traitement_dun_depart_deja_annule(contexte):
    depart = contexte.horloge.instant + timedelta(hours=24)
    contexte.depot.ajouter_etudiant(Student("ETU-001"))
    contexte.depot.ajouter_depart(Departure("DEP-ANNULE", depart, "VERS_CAMPUS", "ANNULE"))
    contexte.depot.ajouter_reservation(
        Reservation("RES-001", "ETU-001", "DEP-ANNULE", "ORDINAIRE")
    )

    try:
        contexte.service.annuler("RES-001", "ETU-001")
    except ErreurMetier as erreur:
        assert erreur.status_code == 501
        assert erreur.code == "DECISION_REQUIRED"
    else:
        raise AssertionError("Le traitement non décidé par OUV-04 doit rester explicite.")


def test_us01_operation_atomique_ne_depasse_pas_la_capacite_sous_concurrence(contexte):
    departure_id = "DEP-DERNIERE-PLACE"
    depart = contexte.horloge.instant + timedelta(hours=24)
    contexte.depot.ajouter_depart(Departure(departure_id, depart, "VERS_CAMPUS"))
    for student_id in ("ETU-A", "ETU-B"):
        contexte.depot.ajouter_etudiant(Student(student_id))
    for index in range(44):
        student_id = f"ETU-OCCUPE-{index}"
        contexte.depot.ajouter_etudiant(Student(student_id))
        contexte.depot.ajouter_reservation(
            Reservation(f"RES-O-{index}", student_id, departure_id, "ORDINAIRE")
        )
    for index in range(5):
        student_id = f"ETU-PMR-{index}"
        contexte.depot.ajouter_etudiant(Student(student_id, mobilite_reduite=True))
        contexte.depot.ajouter_reservation(
            Reservation(f"RES-P-{index}", student_id, departure_id, "PROTEGEE")
        )

    barriere = Barrier(2)

    def reserver(student_id: str) -> tuple[int, str | None]:
        barriere.wait()
        try:
            contexte.service.reserver(departure_id, student_id)
            return 201, None
        except ErreurMetier as erreur:
            return erreur.status_code, erreur.code

    with ThreadPoolExecutor(max_workers=2) as pool:
        resultats = list(pool.map(reserver, ("ETU-A", "ETU-B")))

    assert sorted(status for status, _ in resultats) == [201, 409]
    assert len(contexte.depot.reservations_actives(departure_id)) == 50
