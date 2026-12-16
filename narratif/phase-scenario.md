
 # PHASES DU SCÉNARIO — NAO BANK

## 1. Contexte narratif

Nao Bank est une banque commerciale fictive française située à Nantes. Elle compte environ 1 200 collaborateurs et 350 000 clients.

Le collectif hacktiviste Naoriste prépare une opération informatique visant à compromettre le système d'information de la banque, perturber ses services numériques, prendre le contrôle de certains comptes et tenter de détruire ses sauvegardes.

Pour mener cette opération, les Naoristes s'appuient notamment sur une complicité interne : un stagiaire analyste du SOC de Nao Bank, qui transmet secrètement des informations au collectif.

Les joueurs doivent enquêter sur l'attaque, identifier les activités suspectes et protéger les ressources de la banque.

Le scénario se joue en **une seule partie** : dans chaque équipe SOC, 3 défenseurs (défis **N**, « normal ») et 1 traître désigné en secret (défis **T**, « traître ») jouent en même temps. Deux formats existent : la **Formation de 4 h** (horloge 3:00:00) et la **JPO de 10 min** (horloge 10 → 5 → 0, sans traître). Le détail des défis est dans `narratif/defis.md`.

---

## 2. Phase 1 — Accès initial et détection

**Formation :** actes 1 et 2 (0:20–1:40 de partie), horloge 3:00:00 → 2:00 (saut possible à l'accès initial).
**JPO :** « Accès », horloge 10:00 → 5:00.

### Situation

Le système de supervision de Nao Bank présente les premiers signes d'une activité suspecte. Les journaux informatiques révèlent des connexions inhabituelles et des éléments liés aux activités de reconnaissance des Naoristes.

Les équipes SOC doivent analyser ces informations pour comprendre l'origine de la menace.

### Défis associés

**Défenseurs (N) — Défi 1 : Détecter les premiers signes de l'attaque.**

Les joueurs analysent les journaux informatiques, identifient les activités suspectes et comprennent les objectifs des Naoristes.

**Traîtres (T) — Défi 1 : Orienter l'enquête sur une mauvaise piste.**

La taupe tente de convaincre les autres joueurs que l'origine de l'attaque se trouve chez un prestataire externe.

### Intervention narrative

Les Naoristes affichent leur premier message pour annoncer leur présence dans l'environnement informatique de la banque.

**Traîtres uniquement (Formation) :** la taupe minimise les premières alertes et cherche à détourner l'attention des joueurs.

### Point de bascule

- **Déclencheur :** le maître du jeu lance la partie. Le passage à la phase 2 intervient lorsque le compte à rebours atteint 05:00 ou lorsque le défi Red n°2 est réussi.
- **Effet en salle :** démarrage de l'horloge, affichage des premières alertes de sécurité et diffusion du premier message des Naoristes.
- **Décision possible :** analyser les alertes et identifier les premiers signes de compromission avant de poursuivre l'investigation.
- **Conséquence attendue :** une bonne analyse permet d'identifier plus rapidement la menace. Une mauvaise analyse peut retarder sa détection.

---

## 3. Phase 2 — Compromission et escalade de l'attaque

**Formation :** acte 3 (1:50–2:50 de partie), horloge 2:00 → 1:00 (saut possible à la latéralisation).
**JPO :** « Pression », horloge 5:00 → 1:00.

### Situation

L'attaque progresse dans le système d'information de Nao Bank. De nouvelles alertes signalent des connexions suspectes et des activités inhabituelles sur certains comptes utilisateurs.

Les joueurs doivent identifier le compte compromis et comprendre les conséquences potentielles de l'intrusion.

En parallèle, les Naoristes cherchent à atteindre les ressources sensibles de la banque, notamment les sauvegardes.

### Défis associés

**Défenseurs (N) — Défi 2 : Identifier la compromission du système.**

Les joueurs examinent les journaux du SIEM, identifient le compte compromis et proposent une mesure de confinement adaptée.

**Défenseurs (N) — Défi 3 : Protéger les sauvegardes.**

Une alerte critique signale une menace contre le serveur de sauvegarde. Les joueurs doivent protéger les sauvegardes et empêcher la propagation de l'attaque.

**Traîtres (T) — Défi 2 : Découvrir les incohérences.**

La taupe tente de minimiser certaines alertes et de détourner l'attention. Les joueurs doivent comparer les journaux, les rapports SOC et les déclarations des différents membres de l'équipe.

### Intervention narrative

Les Naoristes envoient un deuxième message pour accentuer la pression sur les équipes.

**Traîtres uniquement (Formation) :** la taupe fournit des explications trompeuses, notamment en accusant un prestataire externe ou en présentant certaines alertes comme de simples erreurs de configuration.

Le chatbot peut refuser certaines demandes et laisser apparaître progressivement un indice lié à la taupe. Son comportement exact doit être synchronisé avec le mapping Infra et les contenus préparés par Kilian.

### Point de bascule

- **Déclencheur :** le compte à rebours atteint 00:00.
- **Effet en salle :** déclenchement de l'alerte critique, affichage du message final des Naoristes et passage à la phase de dénouement.
- **Décision possible :** identifier les accès compromis, protéger les sauvegardes et prioriser les actions de confinement.
- **Conséquence attendue :** les actions efficaces permettent de limiter l'impact de l'attaque. Les retards ou mauvaises décisions augmentent les risques pour les données et les services de la banque.

---

## 4. Phase 3 — Révélation et impact final

**Formation :** acte 4 (2:50–3:25), puis démasquage (3:25–3:35) et débrief.
**JPO :** « Reprise » (Payer ou Restaurer), horloge 1:00 → 0 ou arrêt, puis débrief.

### Situation

Le compte à rebours arrive à zéro. L'attaque atteint son stade final et les joueurs doivent déterminer si les mesures prises ont permis de protéger Nao Bank.

Cette phase permet également de conclure l'enquête sur la menace interne.

### Défis associés

**Défenseurs (N) :**

Les joueurs évaluent les conséquences de l'attaque, vérifient l'état des sauvegardes et confirment si les ressources essentielles de la banque ont été protégées.

**Traîtres (T) — Défi 3 : Démasquer la taupe.**

Les joueurs recoupent les connexions inhabituelles, les alertes non remontées et la communication fictive avec les Naoristes afin d'identifier le stagiaire analyste comme informateur interne.

### Intervention narrative

Les Naoristes diffusent leur dernier message et annoncent le résultat de leur opération.

**Traîtres uniquement (Formation) :** la taupe tente de défendre sa position et de faire croire que les preuves ont été mal interprétées.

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

En Formation, la découverte des traîtres constitue également un critère de réussite de l'enquête.

---

## 5. Minutage et points de bascule

### Formation 4 h (horloge 3:00:00)

| Phase | Heure de partie | Actes | Horloge | Point de bascule | Déclenché par |
|---|---|---|---|---|---|
| Brief | 0:00–0:20 | — | 3:00:00 figée | Fin du brief, enveloppes distribuées | Game master |
| Phase 1 — Accès initial et détection | 0:20–1:40 | 1 et 2 | 3:00 → 2:00 | **Saut à 2:00** si l'accès initial tient 5 min sans détection (D3) | White team |
| Pause | 1:40–1:50 | — | figée | Reprise | Game master |
| Phase 2 — Compromission et escalade | 1:50–2:50 | 3 | 2:00 → 1:00 | **Saut à 1:00** si la latéralisation réussit (D5) | White team |
| Phase 3 — Révélation et impact final | 2:50–3:25 | 4 | 1:00 → 0 | Impact à 0 (automatique) ou incident contenu (D7) ; RTO de 10 min (D8) | Horloge / white team |
| Démasquage et débrief | 3:25–4:00 | — | arrêtée | Accusation des traîtres (D9) | Game master |

Ajustements : **+5 min** par détection validée (sans dépasser le palier précédent), **−5 min** par erreur d'engagement du Red (`narratif/arbre-de-decision.md`).

### JPO 10 min (horloge 10 → 5 → 0)

| Phase | Temps | Horloge | Point de bascule | Déclenché par |
|---|---|---|---|---|
| Accueil | 0:00–1:00 | 10:00 figée | Le visiteur est installé | Régie |
| Phase 1 — Accès | 1:00–4:00 | 10 → 5 | Le visiteur a repéré le faux mail | Régie |
| Phase 2 — Pression | 4:00–7:00 | 5 → 1 | Téléphone, FAX, chatbot | Régie |
| Phase 3 — Reprise | 7:00–8:00 | 1 → 0 ou arrêt | Bouton **Payer** ou **Restaurer** | Visiteur |
| Débrief | 8:00–10:00 | — | 3 leçons | Animateur |

---

## 6. Synchronisation avec les autres pôles

| Élément narratif | Pôle concerné | Besoin |
|---|---|---|
| Détection des activités suspectes | SOC | Alertes, journaux et événements SIEM |
| Défis N (défenseurs) et T (traîtres) | Hack | Conditions de réussite et conséquences des actions Red |
| Compte à rebours et transitions | Infrastructure | Déclenchement des phases et ajustement du temps |
| Affichage des événements | Infrastructure | Scènes sur les écrans et signaux visuels |
| Messages des Naoristes | Narratif / Fake Data | Messages aux différents paliers |
| Indices et documents de la taupe | Narratif / Fake Data | Communications et preuves fictives |
| Chatbot | Narratif / Fake Data / Infrastructure | Refus, phrase-signature et déclenchement selon la phase |

---

## 7. Objectif final du scénario

Le scénario doit proposer une expérience immersive dans laquelle les joueurs doivent détecter une cyberattaque, comprendre son évolution, protéger les ressources de Nao Bank et prendre des décisions sous pression.

Les défis N mettent l'accent sur la coopération et la défense de l'infrastructure.

Les défis T ajoutent, dans la même partie, une dimension d'enquête interne dans laquelle les joueurs doivent identifier les manipulations de la taupe et réunir suffisamment de preuves pour la démasquer.

Chaque phase doit être synchronisée avec les défis, les événements techniques et les signaux déclenchés dans la salle.
