# US-01 — Réserver une place pour soi

**En tant qu'** étudiant admissible, **je veux** réserver pour moi-même une
place sur un départ à venir, **afin de** garantir ma place pour mon trajet
entre le campus et le centre-ville.

- **Priorité :** Must
- **État de préparation :** Ready
- **Exigences liées :** REQ-F-01 à REQ-F-09, REQ-F-11 et REQ-NF-01
- **Règles liées :** RM-01 à RM-13, RM-15 à RM-17
- **Référence :** [spécification v2](../exigences.md)

## Critères d'acceptation

1. Une réservation n'est acceptée que pour l'étudiant inscrit admissible et
   pour son propre trajet.
2. L'instant 48 heures avant le départ et l'instant une heure avant le départ
   sont inclus dans la fenêtre de réservation.
3. La réservation est refusée si elle dépasse la capacité de 50, la limite
   journalière par direction ou une suspension active.
4. Les places protégées sont appliquées selon le statut de mobilité réduite,
   les cinq places disponibles et l'échéance de deux heures.
5. Une réservation acceptée est confirmée immédiatement; aucune réservation
   ne peut contourner la limite de capacité.
6. Une demande refusée ne crée pas de réservation et n'occupe pas une place;
   chaque exemple de refus ci-dessous isole une seule cause de refus.

## Exemples concrets de décision

Pour chaque exemple, toutes les conditions non mentionnées sont valides :
l'étudiant réserve pour lui-même, le départ est réservable, la capacité et la
limite journalière sont respectées, aucune suspension n'est active et une
place de la catégorie appropriée est disponible, sauf lorsque la situation
teste précisément l'une de ces règles.

| Situation | Décision attendue | Règle métier applicable |
|---|---|---|
| Étudiant inscrit, départ dans 24 heures, une place ordinaire disponible. | Accepter et confirmer immédiatement. | RM-01, RM-06 à RM-08 |
| Même situation, mais la personne n'est pas inscrite pour l'année en cours. C'est l'unique écart. | Refuser. | RM-01 |
| La demande arrive exactement 48 heures avant le départ. | Accepter si les autres conditions sont réunies. | RM-06 |
| La demande arrive 48 heures et une minute avant le départ. | Refuser : la fenêtre n'est pas encore ouverte. | RM-06 |
| La demande arrive exactement une heure avant le départ. | Accepter si les autres conditions sont réunies. | RM-07 |
| La demande arrive 59 minutes avant le départ. | Refuser : la fenêtre est fermée. | RM-07 |
| Le départ compte 49 réservations et il reste une place de la catégorie permise. | Accepter la cinquantième réservation. | RM-02 |
| Le départ compte déjà 50 réservations; l'étudiant est autrement admissible. | Refuser uniquement parce que la capacité est atteinte. | RM-02 |
| L'étudiant a déjà une réservation active vers le campus ce jour-là et demande un départ vers le centre-ville. | Accepter si les autres règles sont satisfaites. | RM-04 |
| L'étudiant a déjà une réservation active vers le campus ce jour-là et demande un autre départ vers le campus. | Refuser uniquement pour la limite d'une réservation dans cette direction ce jour-là. | RM-04 |
| L'étudiant avait une réservation dans cette direction le même jour, mais l'a annulée avant la fermeture. Il réserve à nouveau. | Accepter si les autres règles sont satisfaites. | RM-04, RM-05 |
| Un étudiant à mobilité réduite réserve avant l'échéance de deux heures et une place protégée est libre. | Lui attribuer d'abord une place protégée. | RM-10, RM-12 |
| Avant l'échéance, les 45 places ordinaires sont prises, les cinq places protégées sont encore libres et le demandeur n'est pas à mobilité réduite. | Refuser uniquement : les places protégées ne sont pas encore ouvertes aux autres étudiants. | RM-10, RM-11 |
| Un étudiant à mobilité réduite réserve alors que les cinq places protégées sont occupées et qu'une place ordinaire est libre. | Accepter sur une place ordinaire. | RM-12 |
| La demande arrive exactement deux heures avant le départ et une place protégée est encore libre. | Cette place est ouverte à tous; accepter si elle constitue une place disponible. | RM-11 |
| Après l'échéance de deux heures, une place protégée restée libre est demandée par un étudiant ordinaire. | Accepter sur cette place si la capacité totale le permet. | RM-11 |
| Trois heures avant le départ, une réservation protégée est annulée; un autre étudiant occupe une place ordinaire. | La réponse client 8 décrit le déplacement de cet occupant vers la place protégée libérée, ce qui libère sa place ordinaire. Son statut de mobilité n'est pas précisé; le cas de plusieurs candidats reste ouvert. | RM-09, RM-13, OUV-05 |
| L'étudiant est en suspension après sa troisième absence du mois et tente de réserver le 18 mars, après une troisième absence le 12 mars. | Refuser uniquement pour suspension active. | RM-15 |
| Dans le même cas, l'étudiant tente de réserver à partir du 19 mars, après les sept jours indiqués par le client. | Accepter si les autres conditions sont réunies. | RM-15 |
| L'étudiant a eu deux absences en mars, aucune suspension active et une absence antérieure ne s'étend pas comme suspension. Il réserve en avril. | Le compteur de mars n'est pas reporté; accepter selon les autres règles d'avril. | RM-17 |
| Une suspension issue d'une absence du 12 mars est active; une nouvelle absence survient le 15 mars. L'étudiant tente de réserver le 20 mars. | Refuser : la nouvelle absence a redémarré les sept jours depuis le 15 mars. | RM-16 |
| L'étudiant a une réservation active et demande son annulation exactement une heure avant le départ. | Accepter l'annulation. | RM-07, RM-09 |
| La même demande d'annulation est faite 59 minutes avant le départ. | Refuser l'annulation; si l'étudiant ne se présente pas, la réservation non annulée relève de la règle d'absence. | RM-09, RM-14 |
| Un étudiant admissible tente de réserver pour un autre étudiant. | Refuser uniquement parce qu'une réservation ne peut être faite que pour soi-même. | RM-03 |

## Questions ouvertes non bloquantes pour cette story

- La convention temporelle exacte de « par jour » reste ouverte (OUV-02);
  les exemples journaliers utilisent une même date non ambiguë.
- La réponse client 8 ne précise pas le statut de mobilité requis pour
  l'occupant d'une place ordinaire déplacé selon RM-13; le choix entre
  plusieurs candidats reste également ouvert (OUV-05).
- La méthode de vérification de la carte étudiante et de l'inscription n'est
  pas fixée (OUV-01); aucune technologie n'est imposée par cette story.

## Traçabilité des tests TP4

Les lignes du tableau d'exemples sont identifiées `E01` à `E24`, dans leur
ordre d'apparition. Chaque exemple possède un test du Service et un test HTTP
paramétrés dans
[`tests/test_us01_exemples.py`](../../../tests/test_us01_exemples.py);
les identifiants pytest reprennent le numéro et le libellé de chaque exemple.
Les exemples E17, E22 et E23 exercent l'opération d'annulation US-03 appelée
depuis cette story.

| Critère d'acceptation | Test(s) correspondant(s) |
|---|---|
| 1 — admissibilité et réservation pour soi | `test_us01_critere_1_reservation_pour_etudiant_du_contexte`, `test_us01_critere_1_refuse_un_beneficiaire_different` |
| 2 — bornes H-48 et H-1 incluses | `test_us01_critere_2_bornes_incluses` (deux cas paramétrés) |
| 3 — capacité, limite journalière et suspension | `test_us01_critere_3_refus_des_limites_metier` (trois cas paramétrés) |
| 4 — attribution prioritaire des places protégées | `test_us01_critere_4_pmr_recoit_dabord_une_place_protegee` |
| 5 — ouverture des places restantes à H-2 | `test_us01_critere_5_places_protegees_ouvertes_a_h2` |
| 6 — aucun refus ne crée de réservation | `test_us01_critere_6_refus_ne_cree_pas_de_reservation` |

Le prototype conserve OUV-01, OUV-02 et OUV-05 comme questions ouvertes.
L'annulation d'une réservation d'un départ déjà annulé renvoie un signal
technique `501 DECISION_REQUIRED`; ce signal ne tranche pas OUV-04.
