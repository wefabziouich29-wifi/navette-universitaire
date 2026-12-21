# Contrat API — US-03 : Annuler une réservation

## Référence

- **User Story :** US-03 — Annuler une réservation.
- **Objectif :** permettre à l'étudiant établi dans le contexte de l'appelant
  d'annuler sa propre réservation active.
- **Exigences liées :** REQ-F-04, REQ-F-06, REQ-F-08 et REQ-F-09.
- **Règles métier appliquées :** RM-03, RM-04, RM-05, RM-07, RM-09, RM-13
  et RM-14.

## Opération

**POST** `/reservations/{reservationId}/cancel`

Annule la réservation identifiée par `reservationId` si elle appartient à
l'étudiant établi dans le contexte de l'appelant.

L'identité de l'étudiant vient uniquement du contexte établi de l'appelant.
Le contrat n'ajoute aucun paramètre `studentId` dans l'URL ni aucune technologie
d'identification (OUV-01).

## Paramètres

### Paramètre de chemin

| Nom | Type | Contraintes | Description |
|---|---|---|---|
| `reservationId` | string | Identifiant d'une réservation | Réservation à annuler |

### Paramètres de requête

Aucun.

### Corps de requête

Aucun. L'annulation ne modifie ni le départ ni les informations de la
réservation. Il n'y a pas de champ permettant de remplacer cette réservation
par une autre; RM-09 impose une nouvelle réservation séparée.

## Réponse réussie — HTTP 200

```json
{
  "reservationId": "RES-2026-0312",
  "studentId": "ETU-2026-001",
  "departureId": "DEP-2026-0315-0800",
  "status": "ANNULEE",
  "placeType": "PROTEGEE",
  "cancelledAt": "2026-03-15T07:00:00"
}
```

`status: "ANNULEE"` confirme l'annulation de la réservation. Il ne garantit
pas qu'une place soit immédiatement disponible pour une nouvelle réservation.
Le contrat ne renvoie pas `placeReleased`, qui confondait la libération par le
titulaire avec la disponibilité effective de la place.

## Réponses d'erreur

| HTTP | Code métier | Explication |
|---|---|---|
| 400 | `INVALID_REQUEST` | `reservationId` ou les données nécessaires sont invalides |
| 400 | `RESERVATION_NOT_FOUND` | Aucune réservation identifiable ne correspond à l'identifiant |
| 400 | `CANCELLATION_WINDOW_CLOSED` | La demande est faite après exactement une heure avant le départ; RM-07, RM-09 |
| 400 | `RESERVATION_NOT_BELONGING_TO_STUDENT` | La réservation n'appartient pas à l'étudiant du contexte et ne peut pas être annulée par cet appelant |
| 409 | `RESERVATION_ALREADY_CANCELLED` | La réservation est déjà annulée |

## Règles appliquées

- L'étudiant ne peut annuler que sa propre réservation (RM-03).
- L'annulation est autorisée jusqu'à exactement une heure avant le départ,
  bornes incluses (RM-07, RM-09).
- Après exactement une heure avant le départ, l'annulation est refusée.
- Il n'existe aucune modification de réservation : l'étudiant annule puis
  réserve séparément un autre départ (RM-09).
- Une réservation annulée ne compte plus dans la limite journalière par
  direction (RM-04, RM-05).
- Une réservation non annulée dont l'étudiant ne se présente pas constitue
  une absence (RM-14); l'opération ne décide pas seule de sa création finale.

### Réallocation d'une place protégée

- Si une réservation d'une place protégée est annulée avant H-2 alors qu'un
  autre étudiant occupe une place ordinaire, la réponse client 8 décrit le
  déplacement de cet occupant vers la place protégée libérée (RM-13). Son
  statut de mobilité requis n'est pas précisé (OUV-05).
- Cette réallocation libère une place ordinaire.
- La sélection entre plusieurs candidats et le statut de mobilité requis
  restent ouverts sous OUV-05; le contrat n'ajoute ni priorité ni ordre.
- L'annulation de la réservation et la réallocation applicable sont
  enregistrées dans la même opération atomique, avec une garantie compatible
  avec les réservations concurrentes pour le départ. Une transaction, un
  verrou ou un mécanisme équivalent reste un choix d'implémentation.

### Départ annulé

- Le flux normal et la réponse HTTP 200 ci-dessus s'appliquent à un départ
  planifié.
- Pour un départ déjà annulé, le comportement de la demande d'annulation de
  réservation dépend d'OUV-04. Ce contrat ne décide pas si la réservation peut
  être annulée, si elle est annulée automatiquement, si une absence est
  enregistrée, ni quelle réponse API est renvoyée.
- Le prototype renvoie `501 DECISION_REQUIRED` dans ce cas afin de ne pas
  inventer le comportement métier manquant. Ce signal technique n'est pas une
  décision du client et doit être remplacé après clarification d'OUV-04.

## Critères d'acceptation liés

1. L'annulation à exactement H-1 est autorisée.
2. Une annulation après H-1 est refusée.
3. La réservation annulée ne compte plus dans la limite journalière.
4. Une place protégée libérée avant H-2 peut entraîner le déplacement
  décrit par RM-13; le statut de mobilité requis du candidat reste OUV-05.
5. Aucune modification directe de départ n'est exposée.

## Exemples cohérents avec US-03

### Annulation acceptée exactement à H-1

- Réservation pour `DEP-2026-0315-0800`.
- Demande à `2026-03-15T07:00:00`.
- L'étudiant du contexte est bien le titulaire.
- Réponse HTTP 200 avec `status: "ANNULEE"`; le statut ne garantit pas
  qu'une place soit immédiatement disponible.

### Annulation refusée après H-1

- Même réservation.
- Demande à `2026-03-15T07:01:00`.
- Réponse HTTP 400, `CANCELLATION_WINDOW_CLOSED`.
- La réservation reste active. Si l'étudiant ne se présente pas, RM-14 peut
  être appliquée après la décision encore ouverte d'OUV-03.

### Réallocation liée à une annulation PMR

- Une réservation PMR protégée est annulée.
- Un autre étudiant occupe une place ordinaire.
- La réponse client 8 décrit son déplacement sur la place protégée; son
  statut de mobilité requis reste à clarifier (OUV-05).
- La place ordinaire qu'il libère devient disponible.
- Aucune qualification ou sélection de candidat n'est inventée lorsque
  plusieurs occupants pourraient être concernés (OUV-05).

## Questions explicites

- OUV-03 : l'instant de clôture du pointage et celui où une absence devient
  définitive ne sont pas définis.
- OUV-04 : le traitement des réservations lorsqu'un départ est annulé reste
  ouvert, y compris le traitement d'une demande d'annulation de réservation
  après l'annulation du départ; ce contrat ne définit ni annulation en cascade
  ni notification.
- OUV-05 : la réponse client ne précise pas le statut de mobilité requis
  pour le candidat RM-13 ni le choix entre plusieurs candidats possibles.
