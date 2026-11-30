# US-05 — Respecter la suspension pour absences

**En tant qu'** étudiant, **je veux** que mon admissibilité à réserver tienne
compte de mes absences enregistrées, **afin de** connaître les conséquences
des absences répétées sur mes réservations.

- **Priorité :** Must
- **État de préparation :** Ready
- **Exigences liées :** REQ-F-11
- **Règles liées :** RM-14 à RM-18
- **Référence :** [spécification v2](../exigences.md)

## Critères d'acceptation

1. Une réservation non annulée sans présence enregistrée est comptée comme
   une absence.
2. La troisième absence dans un même mois civil déclenche une suspension de
   sept jours; chaque absence suivante du même mois déclenche aussi une
   période de sept jours.
3. Une nouvelle absence pendant une suspension fait repartir la période de
   sept jours à partir de cette nouvelle absence.
4. Les absences du mois précédent ne sont pas ajoutées au compteur du nouveau
   mois.
5. Une tentative de réservation pendant la suspension est refusée; une
   réservation redevient possible à partir de la date de reprise confirmée
   par le client (exemple : absence déclenchant la suspension le 12 mars,
   reprise à partir du 19 mars).
6. Si le responsable corrige une absence, l'éligibilité est recalculée à
   partir des absences restantes.

## Limite de préparation

L'action ou l'heure qui clôt le pointage et rend une absence définitive
reste à préciser (OUV-03). Les critères portent sur une absence déjà
enregistrée; la story n'invente pas de mécanisme de clôture.
