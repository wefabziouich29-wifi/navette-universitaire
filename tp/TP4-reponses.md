# TP4 — Réponses

Nom : …

## Q1. Lire l'exemple fourni

a) Étant donné qu'un étudiant inscrit demande une réservation pour lui-même,
sans suspension active, pour un départ réservable dans 24 heures et avec une
place ordinaire disponible. Quand il effectue sa demande. Alors le Service
accepte la réservation et l'API renvoie HTTP 201 avec une réservation dont le
statut est `ACTIVE` : exemple E01.

b) Étant donné les mêmes conditions, mais lorsque la demande est faite
exactement 48 heures avant le départ. Quand l'étudiant réserve. Alors la borne
H-48 est incluse dans la fenêtre et la réservation est acceptée : exemple E03.
L'autre borne concernée est H-1, elle est également incluse dans les exemples
E05 et E22.

## Q2. Les exemples qui échouent

Les 24 exemples sont vérifiés actuellement par un test du Service et un test
HTTP. Aucun exemple n'échoue dans la suite locale du 21 décembre 2026 :
`python -m pytest -q` donne 63 tests réussis et aucun test en échec.

| Identifiant | Résultat attendu | Échec constaté | Classification |
|---|---|---|---|
| E01 | Réservation acceptée, place ordinaire | Aucun | Aucun échec |
| E02 | Refus : étudiant non inscrit | Aucun | Aucun échec |
| E03 | Réservation acceptée à H-48 inclus | Aucun | Aucun échec |
| E04 | Refus avant H-48 | Aucun | Aucun échec |
| E05 | Réservation acceptée à H-1 inclus | Aucun | Aucun échec |
| E06 | Refus après H-1 | Aucun | Aucun échec |
| E07 | Cinquantième place acceptée | Aucun | Aucun échec |
| E08 | Refus à capacité atteinte | Aucun | Aucun échec |
| E09 | Acceptation vers le centre-ville malgré une réservation vers le campus | Aucun | Aucun échec |
| E10 | Refus pour le même sens et le même jour | Aucun | Aucun échec |
| E11 | Acceptation après annulation d'une réservation précédente | Aucun | Aucun échec |
| E12 | PMR affecté à une place protégée | Aucun | Aucun échec |
| E13 | Refus quand les places protégées sont réservées aux autres cas | Aucun | Aucun échec |
| E14 | PMR affecté à une place ordinaire si les places protégées sont occupées | Aucun | Aucun échec |
| E15 | Place protégée ouverte à tous à H-2 inclus | Aucun | Aucun échec |
| E16 | Place protégée libérée ouverte à tous | Aucun | Aucun échec |
| E17 | Annulation protégée acceptée et réallocation | Aucun | Aucun échec |
| E18 | Refus pour suspension active | Aucun | Aucun échec |
| E19 | Acceptation après la fin des sept jours de suspension | Aucun | Aucun échec |
| E20 | Acceptation en avril, sans report du compteur de mars | Aucun | Aucun échec |
| E21 | Refus lorsque une nouvelle absence redémarre la suspension | Aucun | Aucun échec |
| E22 | Annulation acceptée à H-1 inclus | Aucun | Aucun échec |
| E23 | Annulation refusée après H-1 | Aucun | Aucun échec |
| E24 | Refus d'une réservation pour un autre étudiant | Aucun | Aucun échec |

E07 avait précédemment échoué lors d'une préparation incorrecte du test : le
départ contenait alors 49 places ordinaires plus cinq places protégées, alors
que l'exemple exige 44 places ordinaires plus cinq places protégées avant la
cinquantième réservation. Cette situation était une erreur de préparation du
test, pas une règle métier non codée. Le jeu de données est corrigé ; E07 passe
dans l'état actuel. Les autres refus du tableau sont des comportements métier
volontaires et ne constituent pas des bugs.

## Q4. Le chevauchement

a) Les réservations portent sur un départ précis. Une demande ne réserve pas une
plage horaire libre sur un calendrier de salle. Il n'y a donc pas de chevauchement
de deux créneaux identique à celui de salles. Pour un même départ, les conflits
vérifiés sont la réservation active déjà existante pour l'étudiant, la limite
d'une réservation par direction et par jour, la capacité de 50 places et la
disponibilité d'une place applicable.

b) Lors de l'annulation, la limite quotidienne est appliquée uniquement aux
réservations actives : une réservation annulée ne bloque plus une nouvelle
demande dans la même direction et le même jour, comme le montre E11. L'annulation
est acceptée exactement à H-1 inclus et refusée à 59 minutes avant le départ,
comme le prévoient E22 et E23. Le service interdit aussi l'annulation d'une
réservation déjà annulée ou appartenant à un autre étudiant. Ces comportements
sont couverts par les tests existants.

La réallocation d'une place protégée lors de l'annulation est prévue uniquement
quand une seule réservation ordinaire peut être déplacée dans le prototype : E17
vérifie ce cas. Le statut de mobilité requis pour le candidat et le choix entre
plusieurs candidats restent ouverts dans OUV-05. L'annulation pour un départ déjà
annulé renvoie `501 DECISION_REQUIRED`, un signal technique qui ne tranche pas la
décision métier ouverte OUV-04.

## Q6. L'intégration continue

a) Le workflow `.github/workflows/tests.yml` se déclenche sur chaque `push` et
sur une `pull_request` dont la branche cible est `main`. Il contient un seul
travail nommé `pytest`, exécuté sur `ubuntu-latest`.

b) À chaque déclenchement, GitHub récupère le dépôt avec `actions/checkout@v4`,
installe Python 3.12 avec `actions/setup-python@v5`, restaure le cache de pip
pour `requirements.txt`, installe les dépendances puis exécute
`python -m pytest`.

c) La vérification locale du 21 décembre 2026 donne **63 tests réussis,
0 test en échec**. Sur GitHub, l'exécution vérifiée pour le dernier état publié
de `tp4-reponses` (run 9, commit `444b64a`) est terminée avec le résultat
`success`. La dernière exécution vérifiée sur un autre état de branche
(branche `fix/tp4-contract-verification`, run 10) est également `success`.
Les modifications locales actuelles de ce document n'ont pas encore été publiées ;
aucune exécution GitHub correspondant à leur nouveau contenu n'est revendiquée.
