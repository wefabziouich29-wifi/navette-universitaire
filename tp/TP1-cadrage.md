# TP1 — Cadrage du projet

## Sujet 7 — Navette universitaire : réservation des places

Équipe : Aya Fayachi, Eya Derouiche, Wafa Bziouich, Afli Marwen

## 1. Vision

### Problème métier (Q1)

Les places des navettes entre le campus et le centre-ville ne sont pas réparties de façon organisée : les navettes du matin sont toujours pleines, les places des étudiants en situation de handicap ne sont pas garanties et des places peuvent être perdues faute de présence des étudiants qui les ont demandées.

La phrase « L'université veut une application pour ses navettes… » décrit déjà une solution et non le problème métier.

### Parties prenantes (Q2)

| Partie prenante | Statut | Intérêt / attente |
| --- | --- | --- |
| Étudiants | Explicite | Réserver une place à l'avance. |
| Représentants des étudiants | Explicite | Réserver plusieurs départs le même jour selon leurs cours. |
| Étudiants en situation de handicap | Explicite | Disposer de places gardées pour eux. |
| Responsable du transport | Explicite | Gérer les trajets et les horaires, suivre la fréquentation. |
| Chauffeurs | Explicite | Savoir qui monte dans leur navette. |
| Chef des chauffeurs | Explicite | Une seule réservation par étudiant et par jour, pour éviter les places perdues. |
| Direction des transports | Explicite (client) | Application fiable et rapide. |
| Service informatique | Potentielle | Hébergement et maintenance. |
| Service handicap de l'université | Potentielle | Identification possible des étudiants concernés. |
| Scolarité | Potentielle | Horaires de cours, comptes étudiants. |

### Objectifs (Q3)

| ID | Objectif |
| --- | --- |
| OBJ-01 | Réduire le taux de places réservées mais non utilisées de [valeur actuelle à mesurer] à [valeur cible à valider] d'ici [délai à valider]. |
| OBJ-02 | Augmenter le taux de demandes de places satisfaites pour les étudiants en situation de handicap sur les départs du matin de [valeur actuelle à mesurer] à [valeur cible à valider] d'ici [délai à valider]. |
| OBJ-03 | Augmenter la proportion de départs dont la fréquentation est suivie par le responsable du transport de [valeur actuelle à mesurer] à [valeur cible à valider] d'ici [délai à valider]. |

### Objectif le plus difficile à mesurer (Q4)

L'objectif « fiable et rapide » est le plus difficile à mesurer : aucun indicateur ni seuil n'est donné. « Fiable » peut signifier l'absence de double réservation, la disponibilité du service ou l'exactitude de la liste des passagers ; « rapide » dépend du moment (pic du matin) et du nombre d'utilisateurs simultanés. Il faut définir des indicateurs (temps de réponse, disponibilité, nombre d'erreurs) puis fixer les valeurs cibles avec le client. L'expression « trop longtemps à l'avance » pose le même problème.

## 2. Périmètre

### Tableau connu / inconnu (Q5)

| Élément | Catégorie | Source ou « à valider » |
| --- | --- | --- |
| Réserver une place dans une navette à l'avance | Dans le périmètre | « Les étudiants doivent pouvoir réserver une place dans une navette à l'avance. » |
| Gérer les trajets et les horaires | Dans le périmètre, à préciser | « Le responsable du transport doit gérer les trajets et les horaires » ; « gérer » est ambigu |
| Suivre la fréquentation des navettes | Dans le périmètre, à préciser | « …et suivre la fréquentation des navettes » ; indicateurs non précisés |
| Permettre aux chauffeurs de savoir qui monte | Dans le périmètre, à préciser | « Les chauffeurs veulent savoir qui monte dans leur navette. » |
| Garder de la place pour les étudiants en situation de handicap | Règle à préciser | « …il faut garder de la place pour les étudiants en situation de handicap. » |
| Limiter la durée d'avance d'une réservation | Règle à préciser | « Une réservation ne doit pas bloquer une place trop longtemps à l'avance. » |
| Éviter les réservations sans présence | Règle à préciser | « Il faut aussi éviter que des étudiants réservent sans venir. » |
| Plusieurs départs par jour ou une seule réservation par jour | Point ouvert (contradiction) | Représentants des étudiants contre chef des chauffeurs |
| Application fiable et rapide | BNF à préciser | « L'application doit être fiable et rapide. » ; non mesurable en l'état |
| 4 navettes, 6 chauffeurs, trajet campus – centre-ville | Contrainte | Description du client |
| Chaque étudiant possède un compte universitaire | Hypothèse | à valider |
| Chaque départ a un horaire fixe et une capacité connue | Hypothèse | à valider |
| Authentification des étudiants (compte universitaire) | Point ouvert | à valider |
| Horaires des départs et capacité des navettes | Point ouvert | à valider |
| Annulation ou modification d'une réservation | Point ouvert | à valider |
| Constat de la présence à la montée | Point ouvert | à valider |
| Conséquence d'une réservation non honorée | Point ouvert | à valider |
| Reconnaissance d'un étudiant en situation de handicap | Point ouvert | à valider |
| Plateforme : web, mobile ou les deux | Point ouvert | à valider |
| Affectation des 6 chauffeurs aux 4 navettes | Point ouvert | à valider |
| Réservation ouverte au personnel et aux enseignants | Point ouvert | à valider |

### Hors périmètre (Q6)

Le paiement ou la facturation du trajet et le suivi GPS en temps réel des navettes sont hors du périmètre décrit : aucune information de la demande ne justifie leur inclusion. L'ouverture de la réservation au personnel et l'affectation des chauffeurs ne peuvent pas être exclues avec certitude ; elles sont classées en points ouverts.

## 3. Exigences

### Tableau des exigences (Q7)

| ID | Exigence | Type | Source |
| --- | --- | --- | --- |
| REQ-F-01 | Le système doit permettre à un étudiant de réserver une place dans une navette pour un départ à venir. | F | « Les étudiants doivent pouvoir réserver une place dans une navette à l'avance. » |
| REQ-F-02 | Le système doit permettre au responsable du transport de gérer les trajets et les horaires. | F | « Le responsable du transport doit gérer les trajets et les horaires » |
| REQ-F-03 | Le système doit permettre au responsable du transport de consulter la fréquentation des navettes. | F | « …et suivre la fréquentation des navettes. » |
| REQ-F-04 | Le système doit permettre à un chauffeur de consulter la liste des étudiants associés à son départ. | F | « Les chauffeurs veulent savoir qui monte dans leur navette. » |
| REQ-F-05 | Le système doit garder des places réservées aux étudiants en situation de handicap sur les départs. | F | « …il faut garder de la place pour les étudiants en situation de handicap. » |
| REQ-NF-01 | Le système doit être fiable, selon des critères de fiabilité [à valider]. | NF | « L'application doit être fiable et rapide. » |

Les autres besoins de la demande (délai maximal de réservation, réservations sans présence, rapidité, nombre de réservations par étudiant et par jour) ne sont pas rédigés en exigences : leurs valeurs ou leurs règles sont à valider avec le client. Le nombre de réservations par étudiant et par jour reste un point ouvert, car les phrases des représentants des étudiants et du chef des chauffeurs se contredisent.

### Critique de deux exigences (Q8)

| Exigence | Problème | Version corrigée ou point ouvert |
| --- | --- | --- |
| REQ-F-06 — Le système doit autoriser plusieurs réservations par étudiant et par jour. | Elle retient la demande des représentants des étudiants et ignore celle du chef des chauffeurs : le client se contredit. | Ne pas rédiger l'exigence. Question au client : un étudiant peut-il réserver plusieurs départs par jour ou une seule réservation par jour ? Si plusieurs, avec quelle limite ? |
| REQ-NF-02 — Le système doit répondre en moins de 2 secondes et être disponible à 99,9 %. | Les valeurs sont inventées : le client dit seulement « fiable et rapide ». | Le système doit répondre en moins de [valeur à valider] secondes et être disponible à [valeur à valider] %. Les seuils sont à demander au client. |

### Analyse de « fiable et rapide » (Q9)

Cette expression n'est pas vérifiable : « fiable » et « rapide » sont subjectifs, sans indicateur ni seuil, et ne précisent ni le contexte (pic du matin) ni le nombre d'utilisateurs. Questions à poser au client :

- Que signifie « fiable » : aucune place attribuée en double, aucune réservation perdue, service disponible aux heures de navette ?
- Quel temps de réponse est acceptable pour réserver une place ?
- Combien d'étudiants réservent simultanément aux heures de pointe ?
- Que doit-il se passer en cas de panne ?
- Quelle indisponibilité est tolérable ?

### Traçabilité

Chaîne : besoin métier → objectif → exigence initiale → source dans la demande client.

| Besoin métier | Objectif | Exigence | Source dans la demande |
| --- | --- | --- | --- |
| Garantir l'accès aux étudiants en situation de handicap | OBJ-02 | REQ-F-05 | « …il faut garder de la place pour les étudiants en situation de handicap. » |
| Piloter l'offre de navettes | OBJ-03 | REQ-F-02, REQ-F-03 | « Le responsable du transport doit gérer les trajets et les horaires et suivre la fréquentation des navettes. » |
| Permettre aux étudiants de planifier leur trajet | OBJ-01 | REQ-F-01 | « Les étudiants doivent pouvoir réserver une place dans une navette à l'avance. » |

## 4. Analyse IA

### Classement des propositions (Q10)

| Proposition IA | Décision | Justification |
| --- | --- | --- |
| 1. Contradiction entre plusieurs départs par jour et une seule réservation par jour | Acceptée | Ambiguïté réelle issue de la demande. |
| 2. Préciser « trop longtemps à l'avance » | Acceptée | Ambiguïté présente dans la demande ; la valeur reste à valider. |
| 3. Préciser « garder de la place » : nombre de places et libération | Acceptée | Ambiguïté présente dans la demande. |
| 4. « Qui monte » : liste des réservations ou présence réelle | Acceptée | Ambiguïté présente dans la demande. |
| 5. « Fiable et rapide » non mesurable | Acceptée | Problème réel ; indicateurs et cibles à définir avec le client. |
| 6. Authentification par le compte universitaire (SSO/LDAP) | À valider | L'identification n'est pas précisée ; ne pas imposer SSO/LDAP. |
| 7. Annulation et modification d'une réservation | À valider | Plausible, mais absente de la demande. |
| 8. Définir « réserver sans venir » et sa conséquence | À valider | La demande donne l'objectif, pas le mécanisme. |
| 9. Liste d'attente automatique quand une navette est pleine | À valider | Plausible, mais non demandée ; à poser en question. |
| 10. SMS de confirmation et rappel 30 minutes avant le départ | Rejetée comme exigence | Fonction et délai inventés ; peut devenir une question. |
| 11. Application mobile native iOS et Android | Rejetée | Choix technique non demandé. |
| 12. Suivi GPS en temps réel et paiement | Rejetée | Aucun support dans la demande. |

### Proposition plausible mais inventée (Q11)

La liste d'attente automatique, avec attribution d'une place libérée, est plausible : les navettes du matin sont toujours pleines et ce mécanisme est courant dans les systèmes de réservation. Elle est dangereuse si elle est acceptée sans vérification : elle augmente le périmètre, ajoute des règles (ordre, délai de confirmation, priorité aux étudiants en situation de handicap), des tests et du temps de développement, sans validation du client. Une proposition plausible n'est pas une exigence valide.

### Ambiguïté relevée grâce à l'IA (Q12)

Le sens de « qui monte » : liste des étudiants ayant réservé ou constat des étudiants réellement montés. Selon la réponse, le système affiche simplement une liste ou doit permettre un pointage à la montée, ce qui est aussi nécessaire pour traiter les réservations sans présence.
