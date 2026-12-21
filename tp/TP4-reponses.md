# TP4 — Réponses et traçabilité

## Story principale

La story principale est **US-01 — Réserver une place pour soi**. Elle est la
première story du backlog et sa priorité est **Must**. Ses 24 exemples et ses
6 critères d'acceptation restent détaillés dans
[`docs/stories/US-01-reserver-une-place.md`](../navette-universitaire-main/docs/stories/US-01-reserver-une-place.md).

## Travail TP4 livré

Le code, les tests et le workflow ont été intégrés à `main` par la
[Pull Request #6](https://github.com/wefabziouich29-wifi/navette-universitaire/pull/6).
Cette synthèse documente le livrable intégré; elle ne prétend pas que le
présent changement documentaire réimplémente ces fonctionnalités.

- **Exemples :** les 24 exemples de US-01 ont chacun un test paramétré du
  Service et un test HTTP dans `tests/test_us01_exemples.py` (48 cas).
- **Critères d'acceptation :** les 6 critères de US-01 sont reliés à des tests
  dans `tests/test_us01_criteres.py`.
- **Règles métier :** les règles de réservation sont portées par
  `app/service.py`, selon l'ordre défini dans le diagramme de séquence US-01.
- **Contrat API :** la réservation utilise
  `POST /departures/{departureId}/reservations`; les erreurs vérifient leurs
  codes et messages, et les succès vérifient la forme complète des réponses.
  Les tests contrôlent aussi les chemins, statuts et champs obligatoires
  exposés par OpenAPI.
- **Vérifications supplémentaires :** les tests couvrent notamment les
  doublons, les départs annulés, les questions ouvertes et la capacité en
  concurrence.
- **Intégration continue :** `.github/workflows/tests.yml` installe Python
  3.12 et exécute `python -m pytest` sur chaque push et chaque pull request
  vers `main`.
- **Résultat local consigné :** `python -m pytest -q` a réussi avec
  **63 tests**.

Les incertitudes métier OUV-01, OUV-02, OUV-04 et OUV-05 restent explicites.
Le dépôt de données est en mémoire; le prototype ne remplace ni une
persistance de production ni un mécanisme d'authentification.

## Correction de processus GitHub

La PR #6 étant déjà fusionnée, la branche de correction doit être créée à
partir du `main` courant. Toute nouvelle PR issue de cette branche est une PR
de suivi documentaire : le code et les tests TP4 sont déjà dans `main`.

La description de cette PR de suivi doit distinguer clairement les documents
ajoutés ici des livrables déjà fusionnés par #6, présenter les vérifications,
et indiquer qu'aucune fusion ne doit avoir lieu avant la revue de la
professeure. Son compte GitHub doit être choisi par l'équipe; il n'est pas
deviné dans ce document.

## Definition of Done

- [x] La story principale, les exemples et les critères testés sont identifiés.
- [x] Le Service contient les règles métier; les tests couvrent le Service et
  le contrat API.
- [x] Le workflow GitHub Actions est configuré pour push et pull request vers
  `main`.
- [x] La suite locale complète passe : 63 tests réussis au dernier contrôle.
- [ ] La description de la PR de suivi est complète et cohérente avec son
  contenu documentaire.
- [ ] La professeure est sélectionnée comme reviewer avec son compte GitHub
  exact, confirmé par l'équipe.
- [ ] La PR reste ouverte jusqu'à la revue et la validation de la professeure.
- [ ] La PR n'est pas fusionnée avant cette validation.
