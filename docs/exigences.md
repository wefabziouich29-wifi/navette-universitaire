# Spécification des exigences — version 2

**Projet :** Sujet 7 — Navette universitaire : réservation des places
**Références :** [TP1-cadrage.docx](../TP1-cadrage.docx),
[réponses du client](../responses.md) et
[réponses TP1](../tp/TP1-reponses.md).
**Autorité métier :** les réponses numérotées du client dans `responses.md`
prévalent sur les hypothèses et points ouverts du TP1. La correction de
référence du TP1 est adaptée au sujet et n'est pas une correction officielle.

## 1. Convention de statut et de traçabilité

- **Inchangée :** reprend une exigence déjà formulée au TP1 sans changement
  substantiel.
- **Modifiée :** reprend un besoin du TP1, précisé ou corrigé par une réponse
  du client.
- **Nouvelle :** exigence ajoutée à partir d'une réponse du client.
- **Origine :** `TP1` désigne le document de cadrage; `réponse client N`
  désigne la réponse numérotée N de `responses.md`.
- Les règles métier sont identifiées séparément par `RM-xx`. Elles sont
  confirmées, sauf mention explicite « décision de périmètre » ou « point
  ouvert ».

## 2. Exigences fonctionnelles

| ID | Exigence | Origine | Statut |
|---|---|---|---|
| REQ-F-01 | Le système permet à un étudiant admissible de consulter les départs à venir et de réserver une place pour lui-même sur un départ choisi. | TP1, exigence initiale REQ-F-01; réponses client 1, 2, 4, 5 et 12 | Modifiée |
| REQ-F-02 | Le système n'autorise une réservation que pour un étudiant inscrit à l'université pendant l'année universitaire en cours. Les personnels et visiteurs ne sont pas admissibles. | Réponse client 1 | Nouvelle |
| REQ-F-03 | Une réservation est faite par l'étudiant pour lui-même; le système ne permet pas de réserver pour une autre personne. | Réponse client 4 | Nouvelle |
| REQ-F-04 | Le système autorise une réservation à partir de 48 heures avant le départ et jusqu'à l'heure située exactement une heure avant le départ, bornes incluses. | TP1, REQ-F-01 (réservation à l'avance); réponse client 5 | Modifiée |
| REQ-F-05 | Le système refuse toute réservation qui ferait dépasser 50 réservations pour un départ. Cette limite s'applique à tous les acteurs, y compris au responsable. | Réponses client 4 et 10 | Nouvelle |
| REQ-F-06 | Le système limite un étudiant à une réservation active par direction et par jour, avec au plus une dans chaque direction. Une réservation annulée ne compte pas dans cette limite. | TP1, point ouvert sur la limite journalière; réponse client 12 | Modifiée |
| REQ-F-07 | Lorsqu'une réservation est acceptée, le système la confirme immédiatement et garantit la place jusqu'au départ, sous réserve d'une annulation autorisée. | Réponse client 2; réponse client 3 pour l'annulation | Nouvelle |
| REQ-F-08 | Le système permet à l'étudiant d'annuler sa réservation tant que la fenêtre de réservation est ouverte. Il ne permet pas de modifier une réservation : l'étudiant doit annuler puis réserver un autre départ. | TP1, point ouvert annulation/modification; réponses client 3 et 12 | Modifiée |
| REQ-F-09 | Le système gère les cinq places protégées par navette pour les étudiants à mobilité réduite, leur libération à l'échéance, l'accès de ces étudiants aux places ordinaires lorsque les places protégées sont occupées, et la réaffectation décrite dans RM-13. | TP1, REQ-F-05; réponse client 8 | Modifiée |
| REQ-F-10 | Pour ses départs, le chauffeur peut relever les étudiants réellement présents à l'aide de leur carte étudiante. Le chauffeur ne réserve pas de place. | TP1, REQ-F-04; réponses client 2 et 10 | Modifiée |
| REQ-F-11 | Le système tient compte d'une absence lorsqu'un étudiant ayant une réservation non annulée ne se présente pas. Il applique les suspensions décrites dans RM-15 à RM-18. | TP1, besoin d'éviter les réservations non honorées; réponses client 9 et 10 | Modifiée |
| REQ-F-12 | Le responsable peut créer un départ en précisant son sens, son jour et son heure, et annuler un départ en indiquant un motif. Un départ ayant des réservations est annulé, jamais supprimé. | TP1, REQ-F-02; réponse client 6 | Modifiée |
| REQ-F-13 | Le responsable peut consulter, pour chaque départ, les réservations, les présents, les absents et le taux de remplissage défini par le client, ainsi que le nombre d'étudiants différents transportés par semaine. | TP1, REQ-F-03; réponse client 11 | Modifiée |
| REQ-F-14 | Le chauffeur peut consulter la liste des étudiants de ses départs du jour et pointer les présences de ses départs. | TP1, REQ-F-04; réponses client 2, 10 et 11 | Modifiée |
| REQ-F-15 | Les données des modèles d'horaires hebdomadaires et les données des étudiants, y compris leur mention de mobilité réduite, proviennent des sources universitaires indiquées par le client. Le mécanisme d'import n'est pas spécifié. | Réponse client 7 | Nouvelle |
| REQ-F-16 | Le responsable peut retirer une absence enregistrée par erreur; le système recalcule en conséquence l'éligibilité à une suspension ou sa fin. | Réponse client 10 | Nouvelle |

## 3. Exigence non fonctionnelle

| ID | Exigence | Origine | Statut |
|---|---|---|---|
| REQ-NF-01 | Le système doit être fiable et rapide. Cette exigence initiale reste à rendre vérifiable avec le client; aucun indicateur, seuil, contexte de mesure ou objectif de performance n'est fixé dans cette version. | TP1, REQ-NF-01 et demande initiale (« fiable et rapide ») | Inchangée — à préciser |

Cette exigence ne justifie pas d'inventer une disponibilité, un temps de
réponse, une charge cible ou une architecture.

## 4. Contrainte de contexte

| ID | Contrainte | Origine | Statut |
|---|---|---|---|
| REQ-C-01 | Le contexte de départ comprend quatre navettes et six chauffeurs entre le campus et le centre-ville. Cette donnée ne précise pas l'affectation des chauffeurs aux navettes. | TP1, description du sujet | Inchangée |

## 5. Règles métier confirmées

| ID | Règle | Source |
|---|---|---|
| RM-01 | Seuls les étudiants inscrits à l'université pendant l'année en cours peuvent réserver; personnels et visiteurs sont exclus. | Réponse client 1 |
| RM-02 | Un départ ne peut jamais dépasser 50 réservations. Aucun rôle, y compris le responsable, ne peut dépasser cette capacité. | Réponses client 4 et 10 |
| RM-03 | Chaque étudiant réserve uniquement pour lui-même, jamais pour un autre. | Réponse client 4 |
| RM-04 | Un étudiant peut avoir au plus deux réservations actives par jour : une vers le campus et une vers le centre-ville. | Réponse client 12 |
| RM-05 | Une réservation annulée ne compte pas dans la limite journalière de RM-04. | Réponse client 12 |
| RM-06 | La réservation ouvre exactement 48 heures avant le départ; l'instant d'ouverture est inclus. | Réponse client 5 |
| RM-07 | La réservation ferme exactement une heure avant le départ; l'instant de fermeture est encore inclus pour réserver. Après cet instant, une réservation est refusée. | Réponse client 5 |
| RM-08 | Une réservation acceptée est confirmée immédiatement et sa place est garantie jusqu'au départ, sauf annulation autorisée. | Réponses client 2 et 3 |
| RM-09 | L'annulation est permise jusqu'à l'instant de fermeture de RM-07 inclus. Une réservation ne se modifie pas : elle s'annule puis se réserve à nouveau sur un autre départ. | Réponse client 3 |
| RM-10 | Strictement avant H-2, cinq des 50 places de chaque navette restent protégées pour les étudiants à mobilité réduite. | Réponse client 8 |
| RM-11 | À partir de H-2 inclus, toute place protégée encore libre est ouverte à tous les étudiants. | Réponse client 8 |
| RM-12 | Un étudiant à mobilité réduite prend d'abord une place protégée; lorsque les cinq places protégées sont occupées, il peut prendre une place ordinaire. | Réponse client 8 |
| RM-13 | Lorsque le titulaire PMR annule avant H-2 une réservation occupant une place protégée, la réponse client 8 indique que l'autre étudiant occupant une place ordinaire passe sur la place protégée libérée, ce qui libère sa place ordinaire. Le statut de mobilité requis pour cet occupant n'est pas précisé; sa qualification et la sélection entre plusieurs candidats restent à clarifier (OUV-05). | Réponse client 8 |
| RM-14 | Une réservation non annulée dont l'étudiant ne se présente pas constitue une absence. | Réponse client 9 |
| RM-15 | À la troisième absence d'un étudiant dans un même mois civil, puis à chaque absence suivante de ce mois, une suspension de réservation de sept jours est déclenchée. | Réponse client 9 |
| RM-16 | Une nouvelle absence pendant une suspension fait repartir la période de sept jours à partir de cette nouvelle absence. | Réponse client 9 |
| RM-17 | Le décompte des absences ayant servi au seuil de suspension est réinitialisé au changement de mois; les absences d'un mois ne comptent pas dans le mois suivant. | Réponse client 9 |
| RM-18 | Le responsable peut retirer une absence enregistrée par erreur; cette correction peut lever une suspension si le seuil n'est alors plus atteint. | Réponse client 10 |
| RM-19 | Le chauffeur pointe les étudiants présents de ses départs avec leur carte étudiante et ne réserve jamais. | Réponses client 2 et 10 |
| RM-20 | Le responsable crée les départs (sens, jour, heure) et peut les annuler en donnant un motif. Un départ avec réservations ne doit jamais être supprimé. | Réponse client 6 |
| RM-21 | Les statistiques par départ portent sur les réservations, les présents, les absents et le taux de remplissage; celui-ci est calculé comme présents / 50. | Réponse client 11 |
| RM-22 | Les statistiques hebdomadaires indiquent le nombre d'étudiants différents transportés pendant la semaine. | Réponse client 11 |
| RM-23 | Le responsable voit l'ensemble des statistiques. Un chauffeur voit la liste des étudiants de ses départs du jour. | Réponse client 11 |
| RM-24 | Les modèles d'horaires hebdomadaires et les données des étudiants inscrits avec leur mention de mobilité réduite sont importés depuis les sources universitaires existantes. | Réponse client 7 |

## 6. Périmètre, décisions et incertitudes

### Hors périmètre confirmé pour la version 1

- **Abonnement payant au transport :** exclu de la première version
  (réponse client 13).

### Point de périmètre non décidé

- **Suivi des navettes en temps réel sur une carte :** le client n'a pas
  décidé si cette fonction fera partie du produit (réponse client 14). Elle
  n'est donc ni incluse comme exigence ni déclarée hors périmètre.

### Questions ouvertes

Ces éléments ne constituent pas des exigences décidées et ne doivent pas être
comblés par des suppositions :

| ID | Question à clarifier | Pourquoi cela reste ouvert |
|---|---|---|
| OUV-01 | Comment l'identité, l'inscription en cours et la carte étudiante sont-elles vérifiées lors d'une réservation et d'un pointage? | Le client mentionne la carte et les données de scolarité, sans définir le processus ni une technologie d'authentification. |
| OUV-02 | Quelle convention de date et de fuseau horaire définit « par jour » pour la limite de RM-04? | La limite journalière est confirmée, mais sa convention temporelle n'est pas détaillée. |
| OUV-03 | Quel événement clôt le pointage d'un départ et à quel moment une absence de RM-14 est-elle définitivement enregistrée? | Les présents sont pointés et les absences comptabilisées, mais l'heure ou l'action de clôture n'est pas précisée. |
| OUV-04 | Lorsqu'un départ avec réservations est annulé, quel est le traitement des réservations et comment les étudiants concernés en sont-ils informés? | Le départ doit être annulé avec motif et non supprimé; le client ne précise ni la suite des réservations ni un mécanisme d'information. |
| OUV-05 | Quel statut de mobilité est requis pour qu'un occupant d'une place ordinaire soit déplacé vers une place protégée libérée, et comment choisir si plusieurs candidats sont possibles? | La réponse client 8 décrit le déplacement d'un autre occupant sans préciser son statut de mobilité; elle ne définit pas non plus de sélection entre plusieurs candidats. |
| OUV-06 | Quel format, quelle fréquence, quelle validation et quel traitement des erreurs s'appliquent aux imports des horaires et des données étudiantes? | Les sources sont identifiées de façon générale; le mécanisme d'import ne l'est pas. |
| OUV-07 | À quelle fréquence les statuts d'inscription et de mobilité réduite sont-ils actualisés, et comment traiter une donnée absente ou obsolète? | Le client indique les sources mais pas leur cycle de mise à jour ni les cas d'erreur. |
| OUV-08 | Quelle période exacte définit une semaine pour la statistique RM-22, et comment présenter son résultat? | Le nombre d'étudiants distincts et la granularité hebdomadaire sont confirmés; les bornes et le format ne le sont pas. |
| OUV-09 | Quels indicateurs et seuils mesurables définissent « fiable et rapide »? | La demande initiale ne donne aucune cible vérifiable. |
| OUV-10 | L'affectation des six chauffeurs aux quatre navettes est-elle gérée par le système? | Les nombres sont connus, mais l'affectation n'est pas décrite. |
| OUV-11 | Le suivi en temps réel sur une carte est-il retenu dans une version ultérieure? | Le client indique que la décision n'est pas encore prise. |

### Hypothèses retenues

Aucune hypothèse de technologie, d'architecture, de notification, de
plateforme, de performance, de méthode d'import, de liste d'attente ou
d'affectation des chauffeurs n'est retenue. Les exemples de réservation
utilisent des heures et des dates explicitement données pour illustrer les
bornes confirmées, sans définir un fuseau horaire pour l'ensemble du système.

## 7. Traçabilité exigences — User Stories

| Exigence | User Stories liées |
|---|---|
| REQ-C-01 | Contrainte de contexte; aucune User Story dédiée |
| REQ-F-01 | US-01, US-02 |
| REQ-F-02 | US-01, US-14 |
| REQ-F-03 | US-01 |
| REQ-F-04 | US-01, US-02, US-03 |
| REQ-F-05 | US-01, US-04 |
| REQ-F-06 | US-01, US-03 |
| REQ-F-07 | US-01 |
| REQ-F-08 | US-01, US-03 |
| REQ-F-09 | US-01, US-04 |
| REQ-F-10 | US-06, US-07 |
| REQ-F-11 | US-01, US-05, US-10, US-11 |
| REQ-F-12 | US-08, US-09 |
| REQ-F-13 | US-11, US-12 |
| REQ-F-14 | US-07 |
| REQ-F-15 | US-13, US-14 |
| REQ-F-16 | US-10 |
| REQ-NF-01 | US-01 (qualité transversale à préciser; aucun seuil n'est ajouté aux critères) |

## 8. Règles couvertes par les User Stories et exemples

| Règles | Couverture |
|---|---|
| RM-01 à RM-09 | US-01, tableau d'exemples; US-03 pour annulation |
| RM-10 à RM-13 | US-01, exemples de réservation; US-04, critères d'attribution et de réaffectation |
| RM-14 à RM-18 | US-05 et US-10 |
| RM-19 | US-06 |
| RM-20 | US-08 et US-09 |
| RM-21 | US-11 |
| RM-22 | US-12 |
| RM-23 | US-07, US-11 et US-12 |
| RM-24 | US-13 et US-14; les modalités d'import restent ouvertes |
