# Contrat API — US-01 : Réserver une place

## Référence

- **User Story :** US-01 — Réserver une place pour soi.
- **Objectif :** permettre à l'étudiant identifié par le contexte établi de
  l'appelant de créer une réservation active pour lui-même sur un départ.
- **Exigences liées :** REQ-F-01, REQ-F-02, REQ-F-03, REQ-F-04, REQ-F-05,
  REQ-F-06, REQ-F-07, REQ-F-08, REQ-F-09 et REQ-F-11.
- **Règles métier appliquées :** RM-01, RM-02, RM-03, RM-04, RM-05, RM-06,
  RM-07, RM-08, RM-10, RM-11, RM-12, RM-15, RM-16 et RM-17.

## Opération

**POST** `/departures/{departureId}/reservations`

Crée une réservation pour l'étudiant correspondant à l'identité déjà
établie dans le contexte de l'appelant. La requête ne fournit donc aucun
`studentId` à sélectionner ni aucun bénéficiaire distinct.

Le moyen d'établir cette identité reste ouvert (OUV-01); aucun mécanisme
d'authentification n'est inventé par ce contrat.

## Paramètres

### Paramètre de chemin

| Nom | Type | Contraintes | Description |
|---|---|---|---|
| `departureId` | string | Identifiant existant d'un départ | Départ concerné |

### Paramètres de requête

Aucun.

### Corps de requête

Aucun corps métier distinct n'est nécessaire : une réservation créée par
cette opération concerne le départ désigné et l'étudiant du contexte établissant
l'appel.

## Réponse réussie — HTTP 201

```json
{
  "reservationId": "RES-2026-0312",
  "studentId": "ETU-2026-001",
  "departureId": "DEP-2026-0315-0800",
  "direction": "VERS_CAMPUS",
  "status": "ACTIVE",
  "placeType": "PROTEGEE",
  "departureDateTime": "2026-03-15T08:00:00"
}
```

La réservation est confirmée immédiatement et garantit une place jusqu'au
départ ou à une annulation autorisée (RM-08). Le champ `studentId` dans la
réponse identifie l'étudiant déjà établi par le contexte; il n'est pas reçu
comme choix du bénéficiaire.

## Réponses d'erreur

Les réponses d'erreur du prototype contiennent un code métier stable et un
message lisible en français. Le code est la valeur contractuelle à utiliser
pour distinguer les causes; le message sert à l'affichage utilisateur.

```json
{
  "code": "DEPARTURE_FULL",
  "message": "Le départ a atteint sa capacité de 50 places."
}
```

| HTTP | Code métier | Explication |
|---|---|---|
| 400 | `INVALID_REQUEST` | Le `departureId` ou les données nécessaires sont invalides |
| 400 | `STUDENT_NOT_ELIGIBLE` | L'étudiant du contexte n'est pas inscrit pour l'année universitaire en cours; RM-01 |
| 409 | `RESERVATION_WINDOW_NOT_OPEN` | La demande est faite à plus de 48 heures avant le départ; RM-06 |
| 400 | `RESERVATION_WINDOW_CLOSED` | La demande est faite après exactement une heure avant le départ; RM-07 |
| 409 | `DAILY_DIRECTION_LIMIT_REACHED` | L'étudiant a déjà une réservation active pour cette direction et ce jour; RM-04, RM-05 |
| 409 | `STUDENT_SUSPENDED` | L'étudiant du contexte est dans une suspension active; RM-15, RM-16 |
| 409 | `DEPARTURE_FULL` | Le départ a déjà atteint 50 réservations actives; RM-02 |
| 409 | `NO_AVAILABLE_SEAT` | Aucune place ordinaire ou protégée applicable à l'étudiant n'est disponible |
| 409 | `RESERVATION_ALREADY_EXISTS` | Une réservation active existe déjà pour cet étudiant et ce départ |
| 409 | `DEPARTURE_CANCELLED` | Le départ est annulé et n'accepte pas de nouvelle réservation |

## Règles appliquées

### Admissibilité et identité

- Seul un étudiant inscrit pour l'année universitaire en cours peut réserver
  (RM-01).
- Chaque réservation est faite pour l'étudiant établi dans le contexte de
  l'appelant, jamais pour un autre étudiant (RM-03).
- Cette opération ne désigne pas de bénéficiaire dans son corps ni dans son
  URL.

### Fenêtre de réservation

- La réservation ouvre exactement 48 heures avant le départ (RM-06).
- La fermeture est exactement une heure avant le départ; l'instant H-1 est
  encore autorisé (RM-07).
- Après l'instant H-1, une demande est refusée avec HTTP 400.

### Capacité totale

- Chaque départ est limité à 50 réservations actives au maximum (RM-02).
- Cette limite est indépendante de l'attribution entre places ordinaires et
  places protégées.
- Le contrôle que le départ est planifié, les réservations déjà actives, les
  doublons, la limite journalière, la capacité et les places applicables, leur
  attribution, ainsi que la création doivent former une opération atomique
  pour un même départ. La réservation et l'annulation doivent employer une
  garantie de sérialisation compatible afin d'éviter dépassement de capacité
  ou incohérence d'attribution.
- Une transaction, un verrou par départ ou un mécanisme équivalent sont des
  options d'implémentation, pas une exigence technologique du client.
- Une demande qui atteindrait 51 réservations actives est refusée; la
  cinquantième réservation peut être acceptée.

### État du départ

- Un départ annulé ne reçoit pas de nouvelle réservation; la demande est
  refusée avec HTTP 409, `DEPARTURE_CANCELLED`. Cette conséquence s'applique
  à l'état d'annulation défini par REQ-F-12 et RM-20.

### Places protégées

- Strictement avant H-2, cinq places sont protégées pour les étudiants à
  mobilité réduite (RM-10).
- À partir de H-2 inclus, les places protégées encore libres deviennent
  ouvertes à tous les étudiants (RM-11).
- Le système attribue automatiquement la place selon le statut de mobilité
  réduite de l'étudiant, les places ordinaires disponibles et la règle H-2.
  Le contrat ne fournit aucun choix direct de `PROTEGEE` ou `ORDINAIRE`.
- Avant H-2, un étudiant ordinaire peut recevoir une place ordinaire disponible;
  il n'est pas refusé du seul fait qu'une place protégée lui est inaccessible.
- Un étudiant à mobilité réduite prend d'abord une place protégée. Si les cinq
  places protégées sont occupées, il peut prendre une place ordinaire (RM-12).
- À partir de H-2, les places protégées encore libres peuvent être utilisées
  par tous selon les places disponibles, sans dépasser les 50 réservations
  actives.

RM-13 ne s'applique pas à la création d'une réservation. Elle décrit uniquement
la réallocation d'une place protégée libérée lorsqu'une réservation PMR est
annulée.

### Limite journalière

- Au plus deux réservations actives par jour sont autorisées, une dans chaque
  sens (RM-04).
- Une réservation annulée ne compte plus dans cette limite (RM-05).
- La convention exacte de date ou de fuseau horaire pour « par jour » reste
  ouverte (OUV-02).

### Suspension pour absences

- La troisième absence d'un mois, puis chaque nouvelle absence du même mois,
  déclenche une suspension de sept jours (RM-15).
- Une nouvelle absence pendant une suspension fait repartir les sept jours
  depuis cette nouvelle absence (RM-16).
- Les absences d'un mois ne comptent pas dans le mois suivant (RM-17).

## Critères d'acceptation liés

1. Seul l'étudiant établi dans le contexte peut réserver pour lui-même.
2. Les bornes à 48 heures avant le départ et à exactement une heure avant le
   départ sont incluses.
3. La capacité totale de 50 réservations actives est vérifiée indépendamment
   de l'allocation des places protégées.
4. Strictement avant H-2, les cinq places sont protégées.
5. À partir de H-2 inclus, les places protégées encore libres deviennent
   disponibles à tous les étudiants.
6. Un étudiant à mobilité réduite peut recevoir une place ordinaire lorsque
   les cinq places protégées sont occupées (RM-12).

## Exemples cohérents avec US-01

### Réservation PMR acceptée exactement à H-2

- Départ `2026-03-15T08:00:00`.
- Appel à `2026-03-15T06:00:00`, exactement H-2.
- L'étudiant du contexte est à mobilité réduite.
- Toutes les règles sont respectées.
- Une place protégée encore libre reste disponible à tous à partir de cet
  instant; elle peut être reçue par un étudiant ordinaire ou PMR.
- La réponse peut être HTTP 201 avec `placeType: "PROTEGEE"` pour l'étudiant
  PMR.

### Étudiant PMR utilisant une place ordinaire

- Cinq places protégées occupées.
- Une place ordinaire libre.
- Appel de l'étudiant à mobilité réduite du contexte.
- Résultat HTTP 201 avec `placeType: "ORDINAIRE"` si les autres limites sont
  respectées (RM-12).

### Refus isolés

- Départ `2026-03-15T08:00:00`, appel exactement à
  `2026-03-13T08:00:00` (H-48) : HTTP 201 si les autres règles sont
  respectées.
- À `2026-03-13T07:59:00` pour un départ du `2026-03-15T08:00:00`, il reste
  plus de 48 heures : HTTP 409, `RESERVATION_WINDOW_NOT_OPEN`.
- À exactement `2026-03-15T07:00:00` : HTTP 201 si toutes les autres règles
  sont satisfaites.
- À `2026-03-15T07:01:00` : HTTP 400, `RESERVATION_WINDOW_CLOSED`.
- Départ ayant déjà 50 réservations actives : HTTP 409, `DEPARTURE_FULL`.
- Départ sans place applicable à l'étudiant ordinaire avant H-2 : HTTP 409,
  `NO_AVAILABLE_SEAT`.
- Étudiant déjà suspendu : HTTP 409, `STUDENT_SUSPENDED`.

## Questions explicites

- OUV-01 : la vérification de l'inscription, du statut de mobilité réduite et
  de l'identité du contexte n'est pas spécifiée.
- OUV-02 : la convention de date et de fuseau horaire définissant « par jour »
  reste ouverte.
- OUV-05 : le statut de mobilité requis pour l'occupant d'une place ordinaire
  déplacé selon RM-13 et le choix entre plusieurs candidats restent ouverts.
