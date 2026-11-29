# GÉNIE LOGICIEL

# Correction de référence --- TP1

## Du besoin métier aux premières exigences

**Sujet 7 --- Navette universitaire : réservation des places**

**Équipe :** Aya Fayachi, Eya Derouiche, Wafa Bziouich, Afli Marwen\
**Client :** Direction des transports de l'université

------------------------------------------------------------------------

# 1. Référentiel de la demande client

Les éléments explicitement présents dans l'énoncé sont :

-   L'université dispose de **4 navettes** et de **6 chauffeurs** entre
    le campus et le centre-ville.
-   Les étudiants doivent pouvoir réserver une place dans une navette à
    l'avance.
-   Le responsable du transport doit gérer les trajets et les horaires.
-   Le responsable du transport doit suivre la fréquentation des
    navettes.
-   Les chauffeurs veulent savoir qui monte dans leur navette.
-   Les navettes du matin sont souvent pleines.
-   Des places doivent être gardées pour les étudiants en situation de
    handicap.
-   Une réservation ne doit pas bloquer une place trop longtemps à
    l'avance.
-   Il faut éviter les réservations effectuées par des étudiants qui ne
    se présentent pas.
-   Les représentants des étudiants demandent de pouvoir réserver
    plusieurs départs le même jour.
-   Le chef des chauffeurs souhaite limiter chaque étudiant à une
    réservation par jour.
-   L'application doit être fiable et rapide.

**Règle de lecture :** tout ce qui n'est pas explicitement présent dans
ces éléments doit être traité comme une hypothèse, un point ouvert ou
une proposition à rejeter selon le contexte. Une solution technique ou
une règle métier plausible ne devient pas automatiquement une exigence.

# 2. Partie 1 --- Problème, parties prenantes et objectifs

## Q1 --- Formuler le problème métier

### Réponse de référence

L'organisation actuelle des navettes universitaires ne permet pas de
répartir efficacement les places disponibles entre les étudiants. Les
départs du matin sont souvent complets, les places destinées aux
étudiants en situation de handicap ne sont pas suffisamment garanties et
des places peuvent rester inutilisées lorsque des étudiants réservent
sans se présenter.

### Autres formulations acceptables

-   La gestion des places dans les navettes entre le campus et le
    centre-ville présente des difficultés de disponibilité, d'équité et
    de suivi de la fréquentation.
-   L'université rencontre des difficultés pour organiser les
    réservations et garantir une utilisation effective des places
    disponibles.

### À refuser comme formulation du problème

« Il faut créer une application web/mobile pour les navettes. »

Cette phrase décrit une solution envisagée et non le problème métier à
résoudre.

**Source :** l'énoncé décrit les navettes du matin comme toujours
pleines, demande de préserver des places pour les étudiants en situation
de handicap et signale les réservations sans présence.

## Q2 --- Identifier les parties prenantes

  -----------------------------------------------------------------------
  Partie prenante                     Statut et attente
  ----------------------------------- -----------------------------------
  Étudiants                           Explicite --- réserver une place à
                                      l'avance pour leurs déplacements.

  Représentants des étudiants         Explicite --- pouvoir réserver
                                      plusieurs départs le même jour
                                      selon les cours.

  Étudiants en situation de handicap  Explicite --- disposer de places
                                      préservées pour leurs besoins.

  Responsable du transport            Explicite --- gérer les trajets et
                                      les horaires et suivre la
                                      fréquentation.

  Chauffeurs                          Explicite --- savoir quels
                                      étudiants sont associés à leur
                                      navette et identifier ceux qui
                                      montent.

  Chef des chauffeurs                 Explicite --- limiter les
                                      réservations afin d'éviter les
                                      places perdues.

  Direction des transports            Explicite --- obtenir une
                                      application fiable et rapide ; elle
                                      représente le client.

  Service informatique                Potentielle --- pourrait intervenir
                                      dans l'hébergement et la
                                      maintenance, mais cela n'est pas
                                      indiqué dans la demande.

  Service handicap de l'université    Potentielle --- pourrait contribuer
                                      à l'identification des étudiants
                                      concernés ; ce rôle n'est pas
                                      précisé.

  Service de scolarité                Potentielle --- pourrait fournir
                                      des informations sur les étudiants
                                      ou leurs cours ; aucun échange avec
                                      ce service n'est demandé
                                      explicitement.
  -----------------------------------------------------------------------

### Point d'attention

Une partie prenante n'est pas automatiquement un acteur du futur
système. Le service informatique, le service handicap et la scolarité
sont des parties prenantes potentielles, mais l'énoncé ne leur attribue
pas directement un objectif dans l'application.

## Q3 --- Formuler des objectifs SMART sans inventer de valeurs

### OBJ-01 possible

Réduire le taux de places réservées mais non utilisées de **\[valeur
actuelle à mesurer\]** à **\[valeur cible à valider\]** d'ici **\[délai
à valider\]**.

### OBJ-02 possible

Augmenter le taux de demandes de places satisfaites pour les étudiants
en situation de handicap sur les départs du matin de **\[valeur actuelle
à mesurer\]** à **\[valeur cible à valider\]** d'ici **\[délai à
valider\]**.

### OBJ-03 possible

Augmenter la proportion de départs dont la fréquentation est suivie par
le responsable du transport de **\[valeur actuelle à mesurer\]** à
**\[valeur cible à valider\]** d'ici **\[délai à valider\]**.

### Point d'attention

Les valeurs numériques, les seuils et les délais ne sont pas fournis
dans l'énoncé. Il ne faut donc pas inventer, par exemple, une réduction
de 30 % ou un délai de trois mois. Les champs **\[à mesurer\]** et **\[à
valider\]** sont appropriés à ce stade.

## Q4 --- Identifier l'objectif le plus difficile à mesurer

### Réponse possible

L'objectif lié à une application « fiable et rapide » est le plus
difficile à mesurer, car ces deux qualités sont subjectives en l'absence
d'indicateurs et de seuils.

-   **Fiable** peut désigner l'absence de double réservation, l'absence
    de perte de réservation, la disponibilité du service ou l'exactitude
    des informations de fréquentation.
-   **Rapide** dépend notamment du temps de réponse attendu et du nombre
    d'étudiants qui utilisent le système simultanément, en particulier
    pendant les périodes de forte demande du matin.

Il faut demander au client de préciser les indicateurs et les valeurs
cibles : temps de réponse, disponibilité, nombre d'erreurs tolérées et
charge simultanée attendue.

L'expression « trop longtemps à l'avance » présente le même problème :
elle ne donne aucune durée mesurable.

# 3. Partie 2 --- Ce que l'on sait et ce que l'on ne sait pas

## Q5 --- Tableau de classification de référence

  -----------------------------------------------------------------------
  Élément                 Catégorie               Justification
  ----------------------- ----------------------- -----------------------
  Réserver une place dans Dans le périmètre       Explicitement demandé.
  une navette à l'avance

  Gérer les trajets et    Dans le périmètre, à    Explicitement demandé,
  les horaires            préciser                mais le verbe « gérer »
                                                  est ambigu.

  Suivre la fréquentation Dans le périmètre, à    Explicitement demandé,
  des navettes            préciser                mais les indicateurs
                                                  attendus ne sont pas
                                                  détaillés.

  Permettre aux           Dans le périmètre, à    Explicitement demandé ;
  chauffeurs de savoir    préciser                il faut distinguer la
  qui monte                                       liste des réservations
                                                  du constat de présence
                                                  réelle.

  Garder des places pour  Règle à préciser        Le besoin est
  les étudiants en                                explicite, mais le
  situation de handicap                           nombre de places, leur
                                                  attribution et leur
                                                  éventuelle libération
                                                  ne sont pas indiqués.

  Limiter la durée        Règle à préciser        Le principe est
  pendant laquelle une                            explicite, mais la
  réservation bloque une                          fenêtre de réservation
  place                                           n'est pas définie.

  Éviter les réservations Règle à préciser        L'objectif est
  sans présence                                   explicite, mais la
                                                  définition d'une
                                                  absence et ses
                                                  conséquences ne sont
                                                  pas indiquées.

  Plusieurs départs par   Point ouvert ---        Les représentants des
  jour ou une seule       contradiction           étudiants et le chef
  réservation par jour                            des chauffeurs
                                                  expriment deux attentes
                                                  contradictoires.

  Application fiable et   BNF / qualité à         La qualité est
  rapide                  préciser                explicitement demandée,
                                                  mais elle n'est pas
                                                  mesurable en l'état.

  4 navettes et 6         Contrainte du contexte  Ces quantités sont
  chauffeurs                                      données dans la
                                                  description du client.

  Chaque étudiant possède Hypothèse               Aucun compte ni
  un compte universitaire                         mécanisme
                                                  d'authentification
                                                  n'est mentionné.

  Chaque départ possède   Hypothèse / point à     Les trajets et horaires
  un horaire fixe et une  clarifier               sont mentionnés, mais
  capacité connue                                 la capacité et la
                                                  représentation d'un
                                                  départ ne sont pas
                                                  définies.

  Authentification des    Point ouvert            Le mode
  étudiants par compte                            d'identification n'est
  universitaire                                   pas précisé.

  Horaires et capacité de Point ouvert            Les horaires doivent
  chaque navette                                  être gérés, mais les
                                                  données exactes et les
                                                  capacités ne sont pas
                                                  données.

  Annulation ou           Point ouvert            Aucune règle n'est
  modification d'une                              fournie.
  réservation

  Constat de présence à   Point ouvert            « Savoir qui monte »
  la montée                                       peut désigner une liste
                                                  de réservations ou un
                                                  pointage réel.

  Conséquence d'une       Point ouvert            Le client demande
  réservation non honorée                         d'éviter les absences,
                                                  sans préciser de
                                                  sanction.

  Reconnaissance d'un     Point ouvert            Le besoin est
  étudiant en situation                           explicite, mais la
  de handicap                                     source et le mécanisme
                                                  d'identification ne
                                                  sont pas indiqués.

  Plateforme web, mobile  Point ouvert            Aucun support technique
  ou les deux                                     ou appareil n'est
                                                  imposé.

  Affectation des 6       Point ouvert            Les nombres sont
  chauffeurs aux 4                                fournis, mais
  navettes                                        l'organisation des
                                                  affectations n'est pas
                                                  décrite.

  Réservation ouverte au  Point ouvert            L'énoncé mentionne les
  personnel et aux                                étudiants ; l'accès
  enseignants                                     d'autres catégories
                                                  n'est pas précisé.
  -----------------------------------------------------------------------

### Distinction importante

-   **Hypothèse :** supposition provisoire retenue par l'équipe pour
    avancer.
-   **Point ouvert :** information à demander au client avant de figer
    une règle ou une décision.
-   Une hypothèse importante doit généralement être transformée en
    question à poser au client.

## Q6 --- Définir le hors périmètre

### Correction attendue

La demande contient peu d'éléments permettant de déclarer avec certitude
des fonctionnalités comme étant hors périmètre.

Le paiement ou la facturation du trajet et le suivi GPS en temps réel
des navettes peuvent être considérés comme **non inclus dans le
périmètre initial décrit**, car aucune information de la demande ne
justifie leur inclusion.

En revanche, il ne faut pas exclure automatiquement :

-   la réservation par le personnel ou les enseignants : l'énoncé parle
    des étudiants, mais ne formule pas explicitement une interdiction
    pour les autres catégories ;
-   l'affectation des chauffeurs : six chauffeurs et quatre navettes
    sont mentionnés, mais les règles d'affectation ne sont pas
    précisées.

Ces éléments doivent rester des points ouverts tant que le client ne les
a pas clarifiés.

# 4. Partie 3 --- Premières exigences

## Rappel --- BF, BNF et exigence

  -----------------------------------------------------------------------
  Notion                  Question                Exemple dans le sujet
  ----------------------- ----------------------- -----------------------
  BF --- Besoin           Que doit faire le       Permettre de réserver
  fonctionnel             système ?               une place dans une
                                                  navette.

  BNF --- Besoin non      Avec quelles qualités   Être fiable et rapide.
  fonctionnel             ou contraintes ?

  Exigence                Comment formaliser le   « Le système doit... »
                          besoin de façon précise
                          et vérifiable ?
  -----------------------------------------------------------------------

## Q7 --- Exigences possibles et traçabilité

  -----------------------------------------------------------------------------
  ID             Exigence        Type           Source dans la  Appréciation
                 initiale                       demande
  -------------- --------------- -------------- --------------- ---------------
  REQ-F-01       Le système doit F              « Les étudiants Acceptable. Les
                 permettre à un                 doivent pouvoir règles de
                 étudiant de                    réserver une    réservation
                 réserver une                   place dans une  restent à
                 place dans une                 navette à       préciser.
                 navette pour un                l'avance. »
                 départ à venir.

  REQ-F-02       Le système doit F              « Le            Acceptable
                 permettre au                   responsable du  comme exigence
                 responsable du                 transport doit  initiale, mais
                 transport de                   gérer les       « gérer » est
                 gérer les                      trajets et les  ambigu.
                 trajets et les                 horaires. »
                 horaires.

  REQ-F-03       Le système doit F              « ...et suivre  Acceptable
                 permettre au                   la              comme exigence
                 responsable du                 fréquentation   initiale ; les
                 transport de                   des navettes. » indicateurs
                 consulter la                                   restent à
                 fréquentation                                  définir.
                 des navettes.

  REQ-F-04       Le système doit F              « Les           Acceptable
                 permettre à un                 chauffeurs      comme exigence
                 chauffeur de                   veulent savoir  initiale ; il
                 consulter les                  qui monte dans  faut préciser
                 informations                   leur navette. » si une liste ou
                 des étudiants                                  un pointage est
                 associés à son                                 attendu.
                 départ.

  REQ-F-05       Le système doit F              « ...il faut    Acceptable ;
                 préserver des                  garder de la    nombre et
                 places pour les                place pour les  règles
                 étudiants en                   étudiants en    d'attribution à
                 situation de                   situation de    préciser.
                 handicap sur                   handicap. »
                 les départs
                 concernés.

  REQ-NF-01      Le système doit NF             « L'application Besoin initial
                 être fiable et                 doit être       explicite, mais
                 rapide selon                   fiable et       non vérifiable
                 des critères de                rapide. »       en l'état.
                 qualité à
                 définir avec le
                 client.
  -----------------------------------------------------------------------------

### Remarque sur les exigences non encore formalisées

Les besoins relatifs à la durée maximale d'avance d'une réservation, aux
réservations sans présence et au nombre de réservations par étudiant et
par jour ne doivent pas être transformés en règles chiffrées sans
réponse du client.

La contradiction entre les représentants des étudiants et le chef des
chauffeurs doit rester un point ouvert. Il ne faut pas choisir
arbitrairement l'une des deux propositions.

## Q8 --- Critiquer deux exigences proposées

### a) REQ-F-06 --- « Le système doit autoriser plusieurs réservations par étudiant et par jour. »

**Problème :** cette exigence retient la demande des représentants des
étudiants et ignore celle du chef des chauffeurs. La demande client
contient une contradiction.

**Réponse attendue :** ne pas rédiger cette exigence comme une décision.
Poser la question au client :

« Un étudiant peut-il réserver plusieurs départs par jour ou une seule
réservation par jour ? Si plusieurs réservations sont autorisées, quelle
limite faut-il appliquer ? »

### b) REQ-NF-02 --- « Le système doit répondre en moins de 2 secondes et être disponible à 99,9 %. »

**Problème :** les seuils de deux secondes et de 99,9 % sont inventés.
Le client demande seulement une application « fiable et rapide ».

**Version à préciser :**

« Le système doit répondre en moins de **\[valeur à valider\]** secondes
et être disponible à **\[valeur à valider\] %**. »

Les indicateurs, les conditions de mesure et les seuils doivent être
demandés au client.

## Q9 --- Analyser l'expression « fiable et rapide »

### Pourquoi cette expression n'est-elle pas vérifiable ?

Les termes « fiable » et « rapide » sont subjectifs. Ils ne définissent
ni indicateur, ni seuil, ni contexte de mesure. Ils ne précisent pas non
plus la charge attendue aux heures de pointe.

### Questions acceptables à poser au client

-   Que signifie « fiable » dans ce projet : aucune double réservation,
    aucune réservation perdue, service disponible aux heures de navette
    ou exactitude des listes de passagers ?
-   Quel temps de réponse maximal est acceptable pour effectuer une
    réservation ?
-   Combien d'étudiants peuvent utiliser le système simultanément
    pendant les heures de pointe ?
-   Que doit-il se passer en cas de panne ou d'indisponibilité du
    système ?
-   Quelle durée d'indisponibilité est tolérable ?

Ne pas accepter une valeur cible inventée, par exemple « moins de deux
secondes », si elle n'est pas explicitement présentée comme une
proposition à valider.

# 5. Partie 4 --- Analyse critique assistée par IA

## Objectif de correction

Évaluer la capacité de l'équipe à vérifier chaque proposition par
rapport à la demande source. L'IA n'est pas une autorité : la preuve
reste le besoin exprimé par le client.

## Q10 --- Classer les propositions de l'IA

  -----------------------------------------------------------------------
  Proposition de l'IA     Décision                Justification
  ----------------------- ----------------------- -----------------------
  1\. Signaler la         Acceptée                Ambiguïté réelle
  contradiction entre                             présente dans la
  plusieurs départs par                           demande.
  jour et une seule
  réservation par jour.

  2\. Préciser « trop     Acceptée                Ambiguïté directement
  longtemps à l'avance ».                         issue de la demande ;
                                                  la durée reste à
                                                  valider.

  3\. Préciser « garder   Acceptée                Le besoin est
  de la place » : nombre                          explicite, mais les
  de places et règles de                          modalités ne sont pas
  libération.                                     précisées.

  4\. Clarifier « qui     Acceptée                L'expression peut
  monte » : liste des                             désigner deux besoins
  réservations ou                                 différents.
  présence réelle.

  5\. Rendre « fiable et  Acceptée                Problème réel ;
  rapide » mesurable.                             indicateurs et seuils à
                                                  définir avec le client.

  6\. Imposer une         À valider               L'identification n'est
  authentification par                            pas précisée. Ne pas
  compte universitaire                            imposer une
  (SSO/LDAP).                                     technologie.

  7\. Ajouter             À valider               Fonctionnalités
  l'annulation et la                              plausibles, mais
  modification d'une                              absentes de la demande
  réservation.                                    initiale.

  8\. Définir la notion   À valider               Le problème est
  de réservation sans                             mentionné, mais le
  présence et sa                                  mécanisme et la
  conséquence.                                    sanction ne sont pas
                                                  définis.

  9\. Ajouter une liste   À valider               Proposition plausible,
  d'attente automatique                           mais non demandée.
  lorsque la navette est
  pleine.

  10\. Envoyer un SMS de  Rejetée comme exigence  Fonctionnalité et délai
  confirmation et un                              inventés ; ils peuvent
  rappel 30 minutes avant                         être proposés comme
  le départ.                                      question, pas imposés.

  11\. Développer une     Rejetée                 Choix technique non
  application mobile                              demandé par le client.
  native iOS et Android.

  12\. Ajouter le suivi   Rejetée comme exigence  Aucun élément de la
  GPS en temps réel et le                         demande ne justifie
  paiement.                                       leur inclusion dans le
                                                  périmètre initial.
  -----------------------------------------------------------------------

## Q11 --- Identifier une proposition plausible mais inventée

### Exemple privilégié : la liste d'attente automatique

Une liste d'attente automatique, qui attribuerait une place libérée à un
autre étudiant, est une proposition plausible. Les navettes du matin
sont souvent pleines et ce mécanisme est courant dans les systèmes de
réservation.

### Pourquoi cette proposition est-elle dangereuse si elle est acceptée sans validation ?

-   Elle augmente le périmètre fonctionnel du projet.
-   Elle introduit de nouvelles règles : ordre de la liste, délai de
    confirmation, priorité éventuelle aux étudiants en situation de
    handicap et comportement en cas de désistement.
-   Elle ajoute des scénarios, des tests et du temps de développement.
-   Elle consomme des ressources sans que le client ait demandé ou
    validé cette fonctionnalité.

**Message à retenir :** une proposition plausible n'est pas
automatiquement une exigence valide.

## Q12 --- Identifier une ambiguïté détectée grâce à l'IA

### Exemple : le sens de « savoir qui monte dans leur navette »

Cette expression peut désigner :

1.  la consultation de la liste des étudiants ayant réservé une place ;
2.  le constat des étudiants réellement présents au moment de monter
    dans la navette.

Selon la réponse du client, le système devra seulement afficher une
liste de réservations ou devra également permettre de constater la
présence réelle des étudiants.

Cette distinction est importante, car le suivi de la présence peut aussi
servir à identifier les réservations non honorées.

# 6. Traçabilité attendue à la fin du TP1

**Chaîne minimale : BESOIN MÉTIER → OBJECTIF DU PROJET → EXIGENCE
INITIALE → SOURCE DANS LA DEMANDE CLIENT**

  -----------------------------------------------------------------------
  Besoin métier     Objectif          Exigence          Source dans la
                                                        demande
  ----------------- ----------------- ----------------- -----------------
  Réduire les       OBJ-01            REQ-F-01, à       « Il faut aussi
  places réservées                    préciser par les  éviter que des
  mais non                            règles de         étudiants
  utilisées                           réservation et de réservent sans
                                      présence          venir. »

  Garantir l'accès  OBJ-02            REQ-F-05          « ...il faut
  aux étudiants en                                      garder de la
  situation de                                          place pour les
  handicap                                              étudiants en
                                                        situation de
                                                        handicap. »

  Piloter l'offre   OBJ-03            REQ-F-02,         « Le responsable
  et la                               REQ-F-03          du transport doit
  fréquentation des                                     gérer les trajets
  navettes                                              et les horaires,
                                                        et suivre la
                                                        fréquentation des
                                                        navettes. »

  Permettre aux     OBJ-01            REQ-F-01          « Les étudiants
  étudiants de                                          doivent pouvoir
  planifier leurs                                       réserver une
  déplacements                                          place dans une
                                                        navette à
                                                        l'avance. »

  Permettre aux     À rattacher à un  REQ-F-04          « Les chauffeurs
  chauffeurs de     objectif                            veulent savoir
  préparer et       opérationnel à                      qui monte dans
  suivre la montée  confirmer                           leur navette. »
  -----------------------------------------------------------------------

### Point de vigilance sur la traçabilité

La traçabilité doit permettre de retrouver la phrase du client qui
justifie chaque exigence. Une exigence sans source claire doit être
revue ou marquée comme hypothèse / point à valider.

------------------------------------------------------------------------

# 7. Synthèse de la correction

À la fin du TP1, l'équipe doit avoir compris et distingué :

-   le problème métier et la solution envisagée ;
-   les parties prenantes explicites et potentielles ;
-   les objectifs mesurables sans inventer de valeurs ;
-   les fonctionnalités demandées, les contraintes, les hypothèses et
    les points ouverts ;
-   les besoins fonctionnels et non fonctionnels ;
-   les exigences initiales et leurs sources ;
-   les propositions de l'IA qui sont acceptables, à valider ou à
    rejeter.

**Les décisions non fournies par le client doivent rester ouvertes.**
Les réponses du client aux questions envoyées après le TP1 serviront à
mettre à jour les exigences lors du TP2.
