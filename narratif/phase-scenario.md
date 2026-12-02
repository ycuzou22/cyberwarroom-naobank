
 # PHASES DU SCÉNARIO — NAO BANK

## 1. Contexte narratif

Nao Bank est une banque commerciale fictive française située à Nantes. Elle compte environ 1 200 collaborateurs et 350 000 clients.

Le collectif hacktiviste Naoriste prépare une opération informatique visant à compromettre le système d'information de la banque, perturber ses services numériques, prendre le contrôle de certains comptes et tenter de détruire ses sauvegardes.

Pour mener cette opération, les Naoristes s'appuient notamment sur une complicité interne : Ondo Ella fils Noé, stagiaire analyste au SOC de Nao Bank, qui transmet secrètement des informations au collectif.

Les joueurs doivent enquêter sur l'attaque, identifier les activités suspectes et protéger les ressources de la banque.

Le scénario propose deux expériences :
- **Mode normal :** les joueurs collaborent pour défendre Nao Bank.
- **Mode traître :** la taupe est secrètement intégrée à l'équipe et tente de manipuler l'enquête.

---

## 2. Phase 1 — Accès initial et détection

**Début :** lancement de la partie.
**Compte à rebours :** 10:00.
**Fin :** 05:00.
**Durée prévue :** 5 minutes.

### Situation

Le système de supervision de Nao Bank présente les premiers signes d'une activité suspecte. Les journaux informatiques révèlent des connexions inhabituelles et des éléments liés aux activités de reconnaissance des Naoristes.

Les équipes SOC doivent analyser ces informations pour comprendre l'origine de la menace.

### Défis associés

**Mode normal — Défi 1 : Détecter les premiers signes de l'attaque.**

Les joueurs analysent les journaux informatiques, identifient les activités suspectes et comprennent les objectifs des Naoristes.

**Mode traître — Défi 1 : Orienter l'enquête sur une mauvaise piste.**

La taupe tente de convaincre les autres joueurs que l'origine de l'attaque se trouve chez un prestataire externe.

### Intervention narrative

Les Naoristes affichent leur premier message pour annoncer leur présence dans l'environnement informatique de la banque.

**Mode traître uniquement :** la taupe minimise les premières alertes et cherche à détourner l'attention des joueurs.

### Point de bascule

- **Déclencheur :** le maître du jeu lance la partie. Le passage à la phase 2 intervient lorsque le compte à rebours atteint 05:00 ou lorsque le défi Red n°2 est réussi.
- **Effet en salle :** démarrage de l'horloge, affichage des premières alertes de sécurité et diffusion du premier message des Naoristes.
- **Décision possible :** analyser les alertes et identifier les premiers signes de compromission avant de poursuivre l'investigation.
- **Conséquence attendue :** une bonne analyse permet d'identifier plus rapidement la menace. Une mauvaise analyse peut retarder sa détection.

---

## 3. Phase 2 — Compromission et escalade de l'attaque

**Début :** 05:00.
**Fin :** 00:00.
**Durée prévue :** 5 minutes.

### Situation

L'attaque progresse dans le système d'information de Nao Bank. De nouvelles alertes signalent des connexions suspectes et des activités inhabituelles sur certains comptes utilisateurs.

Les joueurs doivent identifier le compte compromis et comprendre les conséquences potentielles de l'intrusion.

En parallèle, les Naoristes cherchent à atteindre les ressources sensibles de la banque, notamment les sauvegardes.

### Défis associés

**Mode normal — Défi 2 : Identifier la compromission du système.**

Les joueurs examinent les journaux du SIEM, identifient le compte compromis et proposent une mesure de confinement adaptée.

**Mode normal — Défi 3 : Protéger les sauvegardes.**

Une alerte critique signale une menace contre le serveur de sauvegarde. Les joueurs doivent protéger les sauvegardes et empêcher la propagation de l'attaque.

**Mode traître — Défi 2 : Découvrir les incohérences.**

La taupe tente de minimiser certaines alertes et de détourner l'attention. Les joueurs doivent comparer les journaux, les rapports SOC et les déclarations des différents membres de l'équipe.

### Intervention narrative

Les Naoristes envoient un deuxième message pour accentuer la pression sur les équipes.

**Mode traître uniquement :** la taupe fournit des explications trompeuses, notamment en accusant un prestataire externe ou en présentant certaines alertes comme de simples erreurs de configuration.

Le chatbot peut refuser certaines demandes et laisser apparaître progressivement un indice lié à la taupe. Son comportement exact doit être synchronisé avec le mapping Infra et les contenus préparés par Kilian.

### Point de bascule

- **Déclencheur :** le compte à rebours atteint 00:00.
- **Effet en salle :** déclenchement de l'alerte critique, affichage du message final des Naoristes et passage à la phase de dénouement.
- **Décision possible :** identifier les accès compromis, protéger les sauvegardes et prioriser les actions de confinement.
- **Conséquence attendue :** les actions efficaces permettent de limiter l'impact de l'attaque. Les retards ou mauvaises décisions augmentent les risques pour les données et les services de la banque.

---

## 4. Phase 3 — Révélation et impact final

**Début :** 00:00.
**Fin :** fin de partie.
**Durée proposée :** 3 minutes de dénouement, à confirmer avec l'équipe.

### Situation

Le compte à rebours arrive à zéro. L'attaque atteint son stade final et les joueurs doivent déterminer si les mesures prises ont permis de protéger Nao Bank.

Cette phase permet également de conclure l'enquête sur la menace interne.

### Défis associés

**Mode normal :**

Les joueurs évaluent les conséquences de l'attaque, vérifient l'état des sauvegardes et confirment si les ressources essentielles de la banque ont été protégées.

**Mode traître — Défi 3 : Démasquer la taupe.**

Les joueurs recoupent les connexions inhabituelles, les alertes non remontées et la communication fictive avec les Naoristes afin d'identifier Ondo Ella fils Noé comme informateur interne.

### Intervention narrative

Les Naoristes diffusent leur dernier message et annoncent le résultat de leur opération.

**Mode traître uniquement :** la taupe tente de défendre sa position et de faire croire que les preuves ont été mal interprétées.

### Point de bascule

- **Déclencheur :** arrivée du compte à rebours à 00:00.
- **Effet en salle :** arrêt du compte à rebours principal, affichage de l'état final de l'incident et diffusion du message de conclusion.
- **Décision possible :** confirmer la réussite du confinement ou reconnaître que l'attaque a atteint son objectif.
- **Conséquence attendue :** les joueurs obtiennent une conclusion différente selon leurs actions et les objectifs atteints.

### Résultats possibles

**Réussite des équipes Blue :**
- L'attaque est contenue.
- Les accès compromis sont identifiés et neutralisés.
- Les sauvegardes sont protégées.
- Les services essentiels de Nao Bank sont préservés.

**Échec des équipes Blue :**
- Les Naoristes atteignent leur objectif de perturbation.
- Les sauvegardes ou certains services sont menacés.
- Des services bancaires deviennent indisponibles.
- Les équipes doivent préparer les mesures de restauration.

En mode traître, la découverte de la taupe constitue également un critère de réussite de l'enquête.

---

## 5. Gestion du compte à rebours

Le compte à rebours représente la progression de l'attaque et permet de synchroniser les événements narratifs avec les actions des joueurs.

| Phase | Début | Fin | Durée |
|---|---:|---:|---|
| Phase 1 — Accès initial et détection | 10:00 | 05:00 | 5 minutes |
| Phase 2 — Compromission et escalade | 05:00 | 00:00 | 5 minutes |
| Phase 3 — Révélation et impact final | 00:00 | Fin de partie | 3 minutes proposées |

### Déclenchement des transitions

| Transition | Déclencheur | Type | Émetteur |
|---|---|---|---|
| Lancement → Phase 1 | Le maître du jeu lance la partie | Manuel | Console du maître du jeu |
| Phase 1 → Phase 2 | Chrono à 05:00 ou réussite du défi Red n°2 | Automatique | Orchestrateur |
| Phase 2 → Phase 3 | Chrono à 00:00 | Automatique | Orchestrateur |
| Phase 3 → Fin | Fin du dénouement et décision du maître du jeu | Manuel | Maître du jeu |

L'orchestrateur est proposé comme mécanisme central de déclenchement des transitions. Les services de la salle doivent respecter la phase active et ne pas afficher les événements des phases suivantes avant leur déclenchement.

### Ajustement du temps

Les décisions des joueurs peuvent influencer le temps restant :

- Une bonne décision peut accorder du temps supplémentaire.
- Une mauvaise décision peut réduire le temps disponible.
- Les ajustements doivent être déclenchés et enregistrés par le système de jeu.

Le nombre exact de secondes gagnées ou perdues reste à définir avec les pôles SOC, Hack et Infrastructure.

---

## 6. Synchronisation avec les autres pôles

| Élément narratif | Pôle concerné | Besoin |
|---|---|---|
| Détection des activités suspectes | SOC | Alertes, journaux et événements SIEM |
| Défis du mode normal et du mode traître | Hack | Conditions de réussite et conséquences des actions Red |
| Compte à rebours et transitions | Infrastructure | Déclenchement des phases et ajustement du temps |
| Affichage des événements | Infrastructure | Scènes sur les écrans et signaux visuels |
| Messages des Naoristes | Narratif / Fake Data | Messages aux différents paliers |
| Indices et documents de la taupe | Narratif / Fake Data | Communications et preuves fictives |
| Chatbot | Narratif / Fake Data / Infrastructure | Refus, phrase-signature et déclenchement selon la phase |

---

## 7. Objectif final du scénario

Le scénario doit proposer une expérience immersive dans laquelle les joueurs doivent détecter une cyberattaque, comprendre son évolution, protéger les ressources de Nao Bank et prendre des décisions sous pression.

Le mode normal met l'accent sur la coopération et la défense de l'infrastructure.

Le mode traître ajoute une dimension d'enquête interne dans laquelle les joueurs doivent identifier les manipulations de la taupe et réunir suffisamment de preuves pour la démasquer.

Chaque phase doit être synchronisée avec les défis, les événements techniques et les signaux déclenchés dans la salle.
