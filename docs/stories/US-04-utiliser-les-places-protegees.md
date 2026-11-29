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

1. Avant l'échéance de deux heures, cinq places par navette restent protégées
   pour les étudiants à mobilité réduite; leur réservation utilise d'abord
   une place protégée disponible.
2. Si les cinq places protégées sont occupées, un étudiant à mobilité réduite
   peut utiliser une place ordinaire disponible.
3. À partir de l'instant situé exactement deux heures avant le départ, les
   places protégées encore libres deviennent disponibles à tous les
   étudiants.
4. Si une réservation protégée est annulée avant cette échéance alors qu'un
   étudiant ordinaire occupe une place ordinaire, l'étudiant ordinaire est
   déplacé vers la place protégée et la place ordinaire est libérée.
5. Cette réaffectation ne permet jamais de dépasser les 50 places du départ.

## Question non bloquante

L'ordre de sélection entre plusieurs étudiants ordinaires pouvant être
déplacés n'est pas spécifié par le client (OUV-05). Les critères restent
vérifiables pour le cas où un étudiant ordinaire occupe une place ordinaire.
