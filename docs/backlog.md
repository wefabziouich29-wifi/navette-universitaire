# Backlog priorisé — TP2

Les priorités sont **Must**, **Should**, **Could** et **Won't**. Le backlog
référence toutes les User Stories individuelles. Les règles confirmées sont
traçables depuis chaque story vers `docs/exigences.md`; les éléments dont le
flux dépend d'une décision ouverte restent **À préciser**. Aucune story n'est
classée **Won't** : l'abonnement payant est une décision de périmètre, pas un
objectif utilisateur à planifier.

| Ordre | ID | User Story | Priorité | État de préparation | Exigences liées |
|---:|---|---|---|---|---|
| 1 | US-01 | Réserver une place pour soi | Must | Ready | REQ-F-01 à REQ-F-09, REQ-F-11, REQ-NF-01 |
| 2 | US-03 | Annuler une réservation | Must | Ready | REQ-F-04, REQ-F-06, REQ-F-08 |
| 3 | US-04 | Utiliser les places protégées | Must | Ready | REQ-F-05, REQ-F-09 |
| 4 | US-05 | Respecter une suspension pour absences | Must | Ready | REQ-F-11 |
| 5 | US-06 | Pointer les présences d'un départ | Must | Ready | REQ-F-10, REQ-F-11 |
| 6 | US-07 | Consulter la liste des départs du jour | Must | Ready | REQ-F-10, REQ-F-14 |
| 7 | US-08 | Créer un départ | Must | Ready | REQ-F-12 |
| 8 | US-02 | Consulter les départs à venir | Should | Ready | REQ-F-01, REQ-F-04 |
| 9 | US-10 | Corriger une absence erronée | Should | Ready | REQ-F-11, REQ-F-16 |
| 10 | US-11 | Consulter les statistiques d'un départ | Should | À préciser | REQ-F-11, REQ-F-13 |
| 11 | US-12 | Consulter le bilan hebdomadaire | Should | À préciser | REQ-F-13 |
| 12 | US-09 | Annuler un départ | Should | À préciser | REQ-F-12 |
| 13 | US-13 | Disposer des départs issus du planning hebdomadaire | Could | À préciser | REQ-F-15 |
| 14 | US-14 | Disposer des données d'inscription et de mobilité réduite | Could | À préciser | REQ-F-02, REQ-F-09, REQ-F-15 |

## Contrôle des priorités et de la préparation

- **14 User Stories** au total; **7 Must**, soit exactement la moitié.
- **9 Ready** et **5 À préciser** selon les règles de préparation du TP2.
- **Must :** US-01, US-03, US-04, US-05, US-06, US-07, US-08.
- **Should :** US-02, US-09, US-10, US-11, US-12.
- **Could :** US-13, US-14.
- **Won't :** aucune story. L'abonnement payant est hors version 1
  (décision client 13); le suivi temps réel reste indécidé (décision client 14).
- **À préciser :** US-09 attend la décision sur les réservations d'un départ
  annulé (OUV-04); US-11 attend la clôture du pointage et la finalisation des
  absences (OUV-03); US-12 attend les bornes hebdomadaires (OUV-08); US-13 et
  US-14 attendent les modalités d'import et d'actualisation (OUV-06 et
  OUV-07).
