from datetime import datetime
from typing import Callable

from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse

from app.depot import Depot
from app.modeles import ApiError, CancellationResponse, ReservationResponse
from app.service import ErreurMetier, ServiceReservation


def creer_app(
    depot: Depot,
    horloge: Callable[[], datetime] | None = None,
    resolve_student_id: Callable[[Request], str | None] | None = None,
) -> FastAPI:
    service = ServiceReservation(depot, horloge)
    contexte_etudiant = resolve_student_id or (
        lambda request: getattr(request.state, "student_id", None)
    )
    app = FastAPI(title="Navette universitaire — API de réservation", version="1.0.0")
    app.state.service = service

    @app.exception_handler(ErreurMetier)
    async def erreur_metier(_: Request, erreur: ErreurMetier) -> JSONResponse:
        return JSONResponse(
            status_code=erreur.status_code,
            content=ApiError(code=erreur.code, message=erreur.message).model_dump(),
        )

    @app.exception_handler(RequestValidationError)
    async def requete_invalide(_: Request, __: RequestValidationError) -> JSONResponse:
        erreur = ApiError(code="INVALID_REQUEST", message="La requête est invalide.")
        return JSONResponse(status_code=400, content=erreur.model_dump())

    @app.post(
        "/departures/{departureId}/reservations",
        status_code=201,
        response_model=ReservationResponse,
        responses={
            400: {"model": ApiError, "description": "Requête invalide ou étudiant non admissible."},
            409: {"model": ApiError, "description": "Conflit métier empêchant la réservation."},
        },
        summary="Réserver une place pour soi (US-01)",
    )
    async def reserver(
        departureId: str,
        request: Request,
    ) -> ReservationResponse:
        student_id = contexte_etudiant(request)
        if student_id is None or (await request.body()).strip():
            raise ErreurMetier(400, "INVALID_REQUEST")
        return service.reserver(departureId, student_id)

    @app.post(
        "/reservations/{reservationId}/cancel",
        response_model=CancellationResponse,
        responses={
            400: {"model": ApiError, "description": "Requête invalide ou réservation non annulable."},
            409: {"model": ApiError, "description": "État actuel incompatible avec l'annulation."},
            501: {"model": ApiError, "description": "Le traitement dépend de la décision OUV-04."},
        },
        summary="Annuler une réservation (US-03)",
    )
    async def annuler(
        reservationId: str,
        request: Request,
    ) -> CancellationResponse:
        student_id = contexte_etudiant(request)
        if student_id is None or (await request.body()).strip():
            raise ErreurMetier(400, "INVALID_REQUEST")
        return service.annuler(reservationId, student_id)

    return app


app = creer_app(Depot())
