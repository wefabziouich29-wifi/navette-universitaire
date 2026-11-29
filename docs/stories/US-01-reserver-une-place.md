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
| Trois heures avant le départ, une réservation protégée est annulée; un étudiant ordinaire occupe une place ordinaire. Un autre étudiant ordinaire demande une place. | Déplacer l'occupant ordinaire vers la place protégée libérée; la place ordinaire libérée peut être attribuée à la nouvelle demande. | RM-09, RM-13 |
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
- En cas de plusieurs étudiants ordinaires pouvant être déplacés lors d'une
  libération, l'ordre de choix reste ouvert (OUV-05). Le critère ci-dessus
  couvre le cas décrit par le client avec un étudiant occupant une place
  ordinaire.
- La méthode de vérification de la carte étudiante et de l'inscription n'est
  pas fixée (OUV-01); aucune technologie n'est imposée par cette story.
