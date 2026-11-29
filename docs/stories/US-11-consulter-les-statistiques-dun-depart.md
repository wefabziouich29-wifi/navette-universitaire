# US-11 — Consulter les statistiques d'un départ

**En tant que** responsable du transport, **je veux** consulter les
réservations, les présences, les absences et le taux de remplissage d'un
départ, **afin de** suivre sa fréquentation.

- **Priorité :** Should
- **État de préparation :** À préciser
- **Exigences liées :** REQ-F-11, REQ-F-13
- **Règles liées :** RM-21, RM-23
- **Référence :** [spécification v2](../exigences.md)

## Critères d'acceptation

1. Pour un départ, le bilan présente le nombre de réservations, de présents
   et d'absents.
2. Le taux de remplissage affiché est calculé comme le nombre de présents
   divisé par 50.
3. Le responsable peut consulter les statistiques de tous les départs.

## Question bloquante

Le moment où un pointage est clôturé et où une réservation sans présence est
définitivement classée comme absence n'est pas défini (OUV-03). Cette
décision est nécessaire pour garantir que le chiffre des absences du bilan
est final.
