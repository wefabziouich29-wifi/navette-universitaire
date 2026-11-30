# US-09 — Annuler un départ

**En tant que** responsable du transport, **je veux** annuler un départ en
indiquant le motif, **afin de** signaler qu'il n'aura pas lieu tout en
conservant son historique.

- **Priorité :** Should
- **État de préparation :** À préciser
- **Exigences liées :** REQ-F-12
- **Règle liée :** RM-20
- **Référence :** [spécification v2](../exigences.md)

## Critères d'acceptation

1. Le responsable doit fournir un motif pour annuler un départ.
2. Un départ ayant des réservations est conservé et marqué comme annulé; il
   n'est jamais supprimé.
3. L'annulation du départ ne modifie pas la limite universelle de 50 places
   pour les autres départs.

## Question bloquante

Le client n'a pas précisé ce qu'il advient des réservations existantes ni
comment les étudiants concernés en sont informés (OUV-04). La story n'est
pas **Ready** avant décision sur ce traitement.
