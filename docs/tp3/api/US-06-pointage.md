# Contrat API — US-06 : Pointer les présences

## Référence

- **User Story :** US-06 — Pointer les présences.
- **Objectif :** permettre au chauffeur de consulter les réservations attendues
  pour un de ses départs et d'enregistrer les présences réellement constatées.
- **Exigences liées :** REQ-F-10, REQ-F-14 et REQ-F-11.
- **Règles métier appliquées :** RM-14 et RM-19. L'événement et le moment
  d'enregistrement officiel d'une absence restent ouverts (OUV-03).

## Consulter les réservations d'un départ

**GET** `/departures/{departureId}/reservations`

Récupère les réservations actives du départ afin d'identifier les étudiants
attendus et de savoir lesquels ont déjà une présence enregistrée.

### Paramètre de chemin

| Nom | Type | Contraintes | Description |
|---|---|---|---|
| `departureId` | string | Identifiant existant d'un départ | Départ concerné |

### Paramètres de requête

Aucun.

## Réponse réussie — HTTP 200

```json
{
  "departureId": "DEP-2026-0315-0800",
  "departureDateTime": "2026-03-15T08:00:00",
  "passengers": [
    {
      "reservationId": "RES-2026-0312",
      "studentId": "ETU-2026-001",
      "presenceRecorded": true
    },
    {
      "reservationId": "RES-2026-0313",
      "studentId": "ETU-2026-002",
      "presenceRecorded": false
    }
  ]
}
```

`presenceRecorded: false` indique seulement qu'aucune présence n'est encore
enregistrée. Selon RM-14, un étudiant ayant une réservation non annulée et qui
ne se présente pas est absent. Ce champ seul ne permet pas de constater le
non-déplacement; l'événement et le moment où l'absence est officiellement
enregistrée restent ouverts (OUV-03).

### Réponses d'erreur

| HTTP | Code métier | Explication |
|---|---|---|
| 400 | `INVALID_REQUEST` | `departureId` est absent ou invalide |
| 400 | `DEPARTURE_NOT_ACCESSIBLE` | Le chauffeur du contexte ne peut pas accéder à ce départ |

Le mécanisme d'attribution des chauffeurs aux départs reste ouvert (OUV-10).
Ce contrat ne suppose aucune affectation particulière.

## Enregistrer une présence

**POST** `/departures/{departureId}/presences`

Permet au chauffeur d'enregistrer qu'un étudiant réellement présent pour ce
départ est associé à une réservation existante du même départ.

### Paramètre de chemin

| Nom | Type | Contraintes | Description |
|---|---|---|---|
| `departureId` | string | Identifiant existant d'un départ | Départ concerné |

### Paramètres de requête

Aucun.

### Corps de requête

| Champ | Type | Obligatoire | Contraintes | Description |
|---|---|---|---|---|
| `reservationId` | string | Oui | Réservation active du même départ | Réservation réellement honorée |

**Exemple :**

```json
{
  "reservationId": "RES-2026-0312"
}
```

Aucun champ ne permet de créer ou de modifier une réservation. Le pointage
conserve la distinction entre réservation et présence. Le chauffeur ne choisit
pas l'instant du pointage dans le corps de la requête.

## Réponse réussie — HTTP 201

```json
{
  "presenceId": "PRE-2026-0315-001",
  "departureId": "DEP-2026-0315-0800",
  "reservationId": "RES-2026-0312",
  "studentId": "ETU-2026-001",
  "pointedAt": "2026-03-15T07:55:00"
}
```

`pointedAt` est généré par le système au moment de l'enregistrement de la
présence. Il ne fixe ni le mécanisme de clôture du départ ni le moment où une
absence relevant de RM-14 est officiellement enregistrée (OUV-03).

## Réponses d'erreur

| HTTP | Code métier | Explication |
|---|---|---|
| 400 | `INVALID_REQUEST` | Corps absent, champ `reservationId` absent ou données invalides |
| 400 | `RESERVATION_NOT_FOUND` | Aucune réservation identifiable ne correspond |
| 400 | `PRESENCE_NOT_ALLOWED_FOR_DRIVER` | Le chauffeur du contexte ne peut pas pointer ce départ |
| 409 | `PRESENCE_ALREADY_RECORDED` | Une présence existe déjà pour cette réservation |
| 400 | `RESERVATION_NOT_FOR_DEPARTURE` | La réservation existe mais ne concerne pas ce départ; la relation ne peut pas être corrigée par une nouvelle tentative inchangée |
| 409 | `RESERVATION_NOT_ACTIVE` | La réservation est annulée ou n'est plus active |

## Règles appliquées

- Le chauffeur pointe les étudiants réellement présents pour ses départs
  (RM-19).
- Le chauffeur ne réserve jamais de place (RM-19).
- La liste GET doit être constituée des réservations actives attendues et
  indiquer si une présence est déjà enregistrée.
- Une présence doit être liée à une réservation active appartenant exactement
  au même départ.
- Une présence ne crée aucune réservation.
- Une présence ne doit pas être enregistrée deux fois pour la même réservation :
  cela évite deux enregistrements contradictoires.
- Une réservation annulée ne peut pas être marquée présente : elle n'est plus
  une réservation active du départ.
- Selon RM-14, une réservation non annulée dont l'étudiant ne se présente pas
  constitue une absence. L'absence de présence enregistrée dans cette
  opération ne suffit pas, à elle seule, à établir le non-déplacement.
- L'événement de clôture du pointage et le moment où une absence est
  officiellement enregistrée restent ouverts (OUV-03).

## Critères d'acceptation liés

1. Le chauffeur peut consulter les étudiants associés aux réservations actives
   de son départ.
2. La consultation indique si une présence a déjà été enregistrée.
3. Le chauffeur peut enregistrer une présence réelle liée à une réservation
   existante du même départ.
4. Le pointage ne crée aucune réservation.
5. Le pointage n'établit pas à lui seul l'absence : RM-14 s'applique à
   l'étudiant qui ne se présente pas et n'a pas annulé; le moment
   d'enregistrement officiel reste ouvert (OUV-03).

## Exemples cohérents avec US-06

### Liste avant pointage

- Réservations actives `RES-2026-0312` et `RES-2026-0313` pour
  `DEP-2026-0315-0800`.
- Une présence est déjà enregistrée pour `RES-2026-0312`.
- `presenceRecorded` vaut `false` pour `RES-2026-0313`.
- Réponse HTTP 200; le champ seul ne constate pas que l'étudiant ne s'est pas
  présenté. Le moment d'enregistrement d'une absence reste OUV-03.

### Pointage accepté

- `reservationId: "RES-2026-0312"`.
- La réservation appartient au départ demandé.
- Elle est active et aucune présence n'existe encore pour elle.
- Réponse HTTP 201 avec une présence distincte de la réservation.

### Pointage refusé

- La réservation appartient à un autre départ : HTTP 400,
  `RESERVATION_NOT_FOR_DEPARTURE`.
- La réservation est annulée : HTTP 409, `RESERVATION_NOT_ACTIVE`.
- Une présence existe déjà : HTTP 409, `PRESENCE_ALREADY_RECORDED`.

## Questions explicites

- OUV-03 : l'événement de clôture et le moment où l'absence RM-14 est
  officiellement enregistrée ne sont pas définis par cette opération.
- OUV-10 : l'attribution exacte des chauffeurs aux départs n'est pas définie.
- OUV-01 : le moyen de vérifier la carte étudiante n'est pas spécifié.
