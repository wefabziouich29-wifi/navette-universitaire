# US-04 — Utiliser les places protégées

**En tant qu'** étudiant à mobilité réduite, **je veux** bénéficier en
priorité des places protégées et pouvoir utiliser une place ordinaire si
elles sont toutes occupées, **afin de** disposer d'une possibilité de
réservation adaptée à ma situation.

- **Priorité :** Must
- **État de préparation :** Ready
- **Exigences liées :** REQ-F-05, REQ-F-09
- **Règles liées :** RM-02, RM-10 à RM-13
- **Référence :** [spécification v2](../exigences.md)

## Critères d'acceptation

1. Strictement avant H-2, cinq places par navette restent protégées pour les
   étudiants à mobilité réduite; leur réservation utilise d'abord une place
   protégée disponible.
2. Si les cinq places protégées sont occupées, un étudiant à mobilité réduite
   peut utiliser une place ordinaire disponible.
3. À partir de H-2 inclus, les places protégées encore libres deviennent
   disponibles à tous les étudiants.
4. Si une réservation protégée est annulée avant H-2 alors qu'un autre
   étudiant occupe une place ordinaire, la réponse client 8 décrit son
   déplacement vers la place protégée libérée et la libération de sa place
   ordinaire. Le statut de mobilité requis pour cet occupant n'est pas précisé;
   son admissibilité comme candidat restant à clarifier sous OUV-05, la
   réallocation effective ne peut pas être déterminée complètement.
5. Cette réaffectation ne permet jamais de dépasser les 50 places du départ.

## Question non bloquante

La réponse client 8 ne précise pas le statut de mobilité requis pour
l'occupant d'une place ordinaire déplacé selon RM-13. Le choix entre plusieurs
candidats reste également ouvert (OUV-05).
