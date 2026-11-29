# US-06 — Pointer les présences

**En tant que** chauffeur, **je veux** pointer les étudiants réellement
présents à mes départs, **afin de** disposer d'un constat de présence fidèle
au trajet effectué.

- **Priorité :** Must
- **État de préparation :** Ready
- **Exigences liées :** REQ-F-10
- **Règle liée :** RM-19
- **Référence :** [spécification v2](../exigences.md)

## Critères d'acceptation

1. Le chauffeur peut enregistrer comme présent un étudiant qui se présente
   pour son départ, en utilisant la carte étudiante conformément à la
   consigne du client.
2. Le pointage porte sur les présences réelles et ne crée pas de réservation.
3. Le chauffeur ne peut pas utiliser cette fonction pour réserver une place
   pour lui-même ou pour un étudiant.

## Limite de préparation

Le moment où un départ est considéré comme pointé/clôturé et où les
réservations non pointées deviennent des absences reste ouvert (OUV-03); il
n'est pas nécessaire pour enregistrer les présents eux-mêmes.
