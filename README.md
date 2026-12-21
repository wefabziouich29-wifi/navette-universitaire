# Sujet 7 — Navette universitaire : réservation des places

## Contexte

Ce projet de génie logiciel porte sur l'organisation de la réservation des
places dans les navettes universitaires entre le campus et le centre-ville.
Le contexte initial décrit quatre navettes et six chauffeurs.

## Organisation du dépôt

- [`navette-universitaire-main/docs/`](navette-universitaire-main/docs/) —
  exigences, backlog, 14 User Stories, contrats API, diagrammes et modèles.
- [`navette-universitaire-main/docs/stories/US-01-reserver-une-place.md`](navette-universitaire-main/docs/stories/US-01-reserver-une-place.md) —
  story principale du TP4 et traçabilité de ses exemples et critères.
- [`app/`](app/) — prototype Python/FastAPI en couches :
  - [`app/main.py`](app/main.py) — routes API;
  - [`app/service.py`](app/service.py) — règles métier de réservation et d'annulation;
  - [`app/depot.py`](app/depot.py) — dépôt en mémoire;
  - [`app/modeles.py`](app/modeles.py) — modèles de domaine et réponses API.
- [`tests/`](tests/) — tests pytest des exemples, critères d'acceptation et règles métier.
- [`.github/workflows/tests.yml`](.github/workflows/tests.yml) — tests automatiques sur GitHub Actions.
- [`responses.md`](responses.md) — réponses du client.
- [`tp/`](tp/) — documents des travaux pratiques.
  - [`tp/TP4-reponses.md`](tp/TP4-reponses.md) — synthèse du TP4, tests, CI
    et Definition of Done.

Les exigences et les règles métier sont consolidées à partir des réponses du
client consignées dans [`responses.md`](responses.md). Le dépôt initial ne
contenait pas de code applicatif; le prototype TP4 suit donc le modèle
Python/FastAPI du dépôt de démonstration du professeur.

## Installer et tester

Le projet et GitHub Actions utilisent Python 3.12.

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m pytest
```

Pour démarrer l'API :

```powershell
python -m uvicorn app.main:app --reload
```

L'identité doit être fournie par le contexte applicatif (`request.state.student_id`)
via un mécanisme d'authentification à définir (OUV-01). Les tests injectent un
résolveur de contexte isolé; aucun en-tête ou mécanisme d'authentification
n'est proposé comme solution de production.

Le dépôt de données est en mémoire et sert au prototype pédagogique : les
données sont perdues au redémarrage. La persistance, l'authentification et les
questions ouvertes listées dans les exigences restent à traiter avant tout
usage réel.
