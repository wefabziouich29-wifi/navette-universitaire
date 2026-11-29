# US-03 — Annuler une réservation

**En tant qu'** étudiant, **je veux** annuler ma réservation tant que les
réservations sont ouvertes, **afin de** libérer mon engagement si je ne peux
plus prendre ce départ.

- **Priorité :** Must
- **État de préparation :** Ready
- **Exigences liées :** REQ-F-04, REQ-F-06, REQ-F-08
- **Règles liées :** RM-04, RM-05, RM-07, RM-09, RM-14
- **Référence :** [spécification v2](../exigences.md)

## Critères d'acceptation

1. L'étudiant peut annuler sa réservation jusqu'à l'instant exactement une
   heure avant le départ, inclus.
2. Après cet instant, l'annulation est refusée; une réservation non annulée
   non honorée compte comme une absence.
3. L'étudiant ne peut pas modifier le départ de sa réservation : il doit
   annuler puis soumettre une réservation distincte pour l'autre départ.
4. Une réservation annulée n'est plus comptée dans la limite journalière par
   direction.
