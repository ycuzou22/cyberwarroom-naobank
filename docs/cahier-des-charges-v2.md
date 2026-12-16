# CyberWarRoom — Cahier des charges v2

> Version du 8 décembre 2026, validée par Yamao (lead). Elle remplace la version « Formation 60 min » du 2 décembre.
> Référence du cap : `orchestration/PROJET.md`. Plan détaillé de la séance 4 : `docs/grille-seance-4.md`.

## 1. Contexte et décisions

Le projet passe à **deux scénarios** sur la même histoire (Nao Bank attaquée par le collectif hacktiviste Naoriste) :

- une **Formation de 4 h maximum**, jouée par des apprenants répartis en trois équipes ;
- une **JPO de 10 min**, tout public (parents et enfants).

| Sujet | Avant (2 déc.) | Maintenant (8 déc.) |
| --- | --- | --- |
| Durée de la Formation | 60 min de jeu, horloge 60 → 40 → 20 → 0 | **4 h maximum** : environ 3 h de jeu en 4 actes, brief et débrief compris |
| Attaque | Scriptée (OpenBAS), jouée par l'équipe de conception | **Jouée par une équipe Red d'apprenants** (4/4 attaquants), guidée par des fiches de mission et la white team |
| Défense | 1 équipe SOC, 1 taupe | **2 équipes SOC**, chacune composée de 3/4 de défenseurs et de **1/4 de traîtres** désignés en secret |
| SIEM | Wazuh proposé | **Elastic**, déjà installé sur le serveur |
| JPO | 10 min, horloge 10 → 5 → 0 | **Inchangée** |

Ce qui ne change pas : la cible (Nao Bank, néobanque fictive nantaise), l'attaquant (Naoriste, hacktiviste idéologique qui ne négocie pas), le chatbot qui dit « non », les services de la salle (horloge, écrans, téléphone, FAX, lumières) et les règles du dépôt (PR vers `main`, commits tagués, tout fictif).

## 2. Ce que le matériel et le réseau permettent

**La Formation 4 h tient sur le serveur actuel, tout juste, à condition que les joueurs utilisent des PC physiques et que les attaques destructrices restent simulées.**

Le serveur du campus est un mini-PC sous **Proxmox VE** : 8 cœurs / 16 threads, 32 Go de RAM dont **≈ 27 Go utilisables**, un SSD NVMe dont **338 Go** pour les VM, une seule carte réseau. Une pile **Elastic** y tourne déjà. Le Wi-Fi est découpé en deux réseaux : **CWR** (équipe, régie) et **CWR-Player** (joueurs).

### 2.1 Budget machine

| Machine | Rôle | Type | vCPU | RAM (Go) | Disque (Go) |
| --- | --- | --- | --- | --- | --- |
| FW-PFSENSE | Pare-feu et routage entre VLAN | VM | 2 | 1 | 10 |
| SIEM-ELASTIC (déjà en place) | SIEM des deux équipes SOC (Kibana, Elastic Security) | VM | 4 | 8 (à relever) | 60 |
| PC-EMP-01, PC-EMP-02 | Postes employés Windows (clones liés d'un modèle) | 2 VM | 2 × 2 | 2 × 4 | 2 × 40 |
| SRV-MAIL | Messagerie + webmail Nao Bank | LXC | 1 | 1,5 | 15 |
| SRV-FICHIERS | Partages de fichiers | LXC | 1 | 1 | 20 |
| SRV-SAUVEGARDE | Sauvegardes (restauration en 10 min) | LXC | 1 | 1 | 40 |
| DMZ-WEB | Site public de Nao Bank + faux profils (OSINT, scan externe) | LXC | 1 | 0,5 | 10 |
| INTERNET-SIM | « Internet » du labo : page de capture du phishing, serveur de l'attaquant | LXC | 1 | 0,5 | 10 |
| GHOSTS | Pilotage des ghost agents | LXC | 2 | 2 | 20 |
| CWR-BUS | Bus MQTT + moteur de l'horloge | LXC | 1 | 0,5 | 5 |
| **Total** | | | **18** | **24** (+ 3 pour Proxmox = 27) | **270** (≈ 68 restent pour les snapshots) |

Aucune marge : pas de 3e poste Windows, pas d'OpenBAS ni de Caldera, pas de VM Kali sur le serveur. Les 9 VM de l'ancien `vms.yml` demandaient 31 Go ; le fichier est réécrit selon ce budget dans la PR #141 (7 VM, 20,5 Go). Les 4 conteneurs DMZ-WEB, INTERNET-SIM, GHOSTS et CWR-BUS restent à ajouter.

### 2.2 Débit réseau (ordres de grandeur, à mesurer avec `ethtool` et `iperf3`)

| Flux | Volume estimé | Règle retenue |
| --- | --- | --- |
| 8 analystes SOC sur Kibana | Faible | — |
| Bureau à distance du SOC B vers les postes Windows | ≈ 1 à 5 Mbit/s par session | 4 sessions maximum |
| Scans Nmap du Red | Quelques Mbit/s | Scans limités aux plages du labo |
| Exfiltration (étape 9) | Pic court | **Jeu de données plafonné à 200 Mo** |
| DDoS du site (étape 11) | Saturerait le lien unique et le processeur | **Simulé** (page « site indisponible » + logs injectés) |
| Internet par le routeur 5G | Variable | **Coupé pour les joueurs** ; tout est téléchargé avant ; Windows Update désactivé |
| Vidéos, sons, FAX | Variable | Lus en local sur les appareils de la salle |

Le goulot probable est le **pare-feu virtuel** (tout le trafic entre VLAN passe par lui) : 2 vCPU et cartes virtio.

### 2.3 Salle et Wi-Fi

- Les joueurs utilisent **CWR-Player**, l'équipe et la régie **CWR**. Le débit Wi-Fi est partagé entre tous les appareils de la borne.
- **Le Red et le SOC ne partagent pas le même réseau** : sinon les attaquants joignent directement le SIEM. Solution à choisir : un réseau « CWR-Red » relié au VLAN Red, le Red en filaire, ou des règles par adresse (la moins sûre).
- Le **Red joue sur ses propres PC** (Kali en clé USB ou VM locale), dans une zone séparée du SOC.
- Les équipements de la salle restent sur CWR ou en filaire, jamais sur CWR-Player. Inventaire : `infra/inventaire-salle-cwr.md`.
- Au moins **5 membres de l'équipe** présents pendant une Formation : game master, 2 white team, 1 infra, 1 animation.

### 2.4 Conséquences sur le scénario

- **Pas de Microsoft 365** dans un labo isolé : le **webmail de Nao Bank** le remplace. Pas d'application OAuth.
- **Scan externe** : il faut une **DMZ** avec le site public de Nao Bank (aujourd'hui, l'attaquant ne voit que le port 25).
- **Phishing** : la page de capture est hébergée sur l'**« Internet simulé »**, joignable depuis les postes en 80/443.
- **Impact** : rançongiciel réel seulement sur le partage de fichiers de test ; wiper et DDoS simulés.
- **OpenBAS et Caldera abandonnés** : le Red est humain ; la white team déclenche les effets de la salle par le bus MQTT.
- **La JPO ne dépend pas du serveur** : un PC de régie, le bus MQTT et des médias locaux suffisent (≈ 6 groupes par heure).

## 3. Scénario 1 — Formation « Opération Blackout » (4 h maximum)

20 min de brief, environ 3 h de jeu en 4 actes avec une pause de 10 min, puis 35 min de démasquage et de débrief. Les apprenants jouent les trois équipes ; l'équipe de conception tient la white team et l'animation. L'arbre de décision maître est dans `narratif/arbre-de-decision.md`.

### 3.1 Équipes (type : 12 apprenants, de 8 à 16 en gardant les proportions)

| Équipe | Effectif | Composition | Mission |
| --- | --- | --- | --- |
| **Red — Naoriste** | 4 | 4/4 attaquants | Dérouler la kill chain jusqu'à l'impact, guidés par une fiche de mission par étape |
| **SOC A — Détection (N1)** | 4 | 3 défenseurs + **1 traître** | Surveiller Kibana, trier les alertes, qualifier, alerter le SOC B |
| **SOC B — Réponse et crise (N2 / CERT)** | 4 | 3 défenseurs + **1 traître** | Investiguer, isoler, corriger, restaurer, piloter la cellule de crise |
| **White team** | 2–3 (équipe projet) | Arbitres | Horloge, validation des détections, injects manuels, indices des traîtres, RTO, score |
| **Game master** | 1 (équipe projet) | Animateur | Brief, narration, rôles secrets, débrief |

Les traîtres sont désignés en secret au brief (une enveloppe par joueur SOC). Ils se connaissent entre eux, pas le Red. Objectifs secrets : égarer l'enquête, minimiser les alertes, protéger un accès du Red, se défendre au démasquage. Chaque traître laisse **3 indices** libérés par la white team : connexions inhabituelles sur son compte, alertes mal remontées, communication fictive retrouvée. **Aucune fiche ne porte le nom d'un membre réel de l'équipe.**

### 3.2 Déroulé étape par étape

| Heure | Acte | Étape (ATT&CK) | Red | SOC A — Détection | SOC B — Réponse | Traîtres | White team et salle |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 0:00–0:20 | Brief | — | Fiche d'équipe, site public de Nao Bank | Prise en main de Kibana | Prise en main des postes et de la sauvegarde | Enveloppe secrète | Horloge figée à **3:00:00** |
| 0:20–0:40 | **Acte 1 — Reconnaissance** | **1. OSINT (20 min)** T1591, T1589 | Collecte 10 informations (site, faux profils, fuite) | Veille : mentions de Nao Bank | — | — | Logs du site public |
| 0:40–0:45 | Acte 1 | **2a. Scan externe (5 min)** T1595 | Nmap sur la DMZ | Règle « scan » sur le pare-feu | — | Le traître A peut classer l'alerte en faux positif | +5 min par détection validée |
| 0:45–0:50 | Acte 1 | **3. Phishing (5 min)** T1566 | Mail piégé (faux portail webmail de Nao Bank) | Mail suspect signalé ? | Bloquer l'expéditeur, prévenir | — | Un ghost agent clique et saisit ses identifiants |
| 0:50–1:05 | **Acte 2 — Intrusion** | **4. Accès initial et exécution (15 min)** T1078, T1204, T1059 | Connexion avec les identifiants volés, script sur le poste | Connexion anormale, processus suspect | Réinitialiser le mot de passe, isoler le poste | Le traître B fournit un compte (variante) | **Saut 3:00 → 2:00** si l'accès tient 5 min sans détection · manifeste vidéo |
| 1:05–1:20 | Acte 2 | **2b. Scan interne (15 min)** T1046, T1087 | Ports internes, annuaire, comptes admin | Pic de requêtes annuaire | Segmenter, couper le poste | — | Indice 1 |
| 1:20–1:40 | Acte 2 | **5. Mauvaise config et élévation (20 min)** T1068 | Exploite le port mal configuré prévu par l'Infra | Alerte sur le service exposé | Corriger la configuration | Le traître A minimise | — |
| 1:40–1:50 | **Pause** | — | — | — | — | Concertation possible | Horloge figée |
| 1:50–2:05 | **Acte 3 — Ancrage** | **6. Persistance (15 min)** T1137 | Règle de transfert automatique dans le webmail | Logs du serveur mail : nouvelle règle | Supprimer la règle, changer le mot de passe | — | Téléphone : message vocal de Naoriste |
| 2:05–2:15 | Acte 3 | **7. Évasion (10 min)** T1562 | Tente de couper la journalisation | Trou dans les logs | Rétablir l'audit | Le traître B masque le trou | Indice 2 |
| 2:15–2:35 | Acte 3 | **8. Latéralisation (20 min)** T1534, T1021 | Mail interne piégé, accès au serveur de fichiers | Volume anormal de mails internes | Isoler le compte | — | **Saut 2:00 → 1:00** si réussi |
| 2:35–2:50 | Acte 3 | **9. Collecte et exfiltration (15 min)** T1114, T1567 | Copie 200 Mo vers l'Internet simulé | Volume sortant anormal (logs du pare-feu) | Couper le flux sortant | — | FAX : extrait « exfiltré » + manifeste |
| 2:50–3:05 | **Acte 4 — Impact** | **10. Atteinte aux sauvegardes (15 min)** T1490 | Supprime ou chiffre les sauvegardes | Accès anormal au serveur de sauvegarde | Protéger la copie hors ligne | Le traître A tente de retarder | Indice 3 |
| 3:05–3:15 | Acte 4 | **11. Impact (10 min)** T1486, T1485, T1498, T1531 | Rançongiciel sur le partage, verrouillage des comptes ; wiper et DDoS simulés | Corrélation d'impact | Déclencher le plan de reprise | — | Horloge à 0 si rien n'est contenu · lumières rouges |
| 3:15–3:25 | Acte 4 | **12. Reprise (RTO 10 min)** | — | Vérifier le retour à la normale | Restaurer en moins de 10 min | Se défendre | Chronomètre du RTO |
| 3:25–3:35 | Démasquage | — | — | Accusation argumentée (vote) | Accusation argumentée (vote) | Plaident leur innocence | Révélation des rôles |
| 3:35–4:00 | Débrief | — | Raconte sa kill chain | Détections vues et ratées | Revue de la réponse | Expliquent leur jeu | Score, consignes du rapport |

### 3.3 Horloge, score et victoire

- **Horloge 3:00:00**, figée au brief, à la pause et au débrief. Saut à **2:00:00** quand l'accès initial tient 5 min sans détection, à **1:00:00** quand la latéralisation réussit. **0** = impact.
- **+5 min** par détection validée par la white team (sans dépasser le palier précédent), **−5 min** par erreur d'engagement du Red.
- **Score /100** : Red 30 · SOC A + SOC B 40 · démasquage 10 · rapport post-incident 20.
- **Victoire des SOC** : incident contenu avant l'étape 11, ou restauration dans le RTO. **Victoire du Red** : horloge à 0. **Victoire des traîtres** : non démasqués.
- **Règles d'engagement** : tout se passe dans le labo isolé ; aucune action vers le réseau du campus ni vers Internet.

## 4. Scénario 2 — JPO « Nao Bank en danger » (10 min, tout public)

Message à retenir : **« On ne négocie pas, on sauvegarde. »** Rien n'est exécuté en direct : tout est rejoué à partir de contenus préparés.

| Temps | Horloge | Temps fort | Ce que vit le visiteur | Ce que dit l'animateur | Services (régie) |
| --- | --- | --- | --- | --- | --- |
| 0:00–1:00 | 10:00 figée | Accueil | Entre dans le « SOC de Nao Bank » | « Tu es analyste chez Nao Bank, une banque en ligne. Une alerte vient de tomber… » | Écran d'accueil |
| 1:00–4:00 | 10 → 5 | **Accès** | Voit le faux mail et l'identifiant volé, cherche l'indice | « Un collègue a cliqué. Regarde l'adresse de l'expéditeur. » | Rejeu du phishing, manifeste vidéo tout public, lumière tamisée |
| 4:00–7:00 | 5 → 1 | **Pression** | Téléphone, FAX, essaie de négocier avec le chatbot | « Essaie de leur parler. » | Chatbot en mode tout public (refus courts, jamais de prix) |
| 7:00–8:00 | 1 → 0 ou arrêt | **Reprise** | Choisit **Payer** ou **Restaurer la sauvegarde** | « Il te reste une minute. Que fais-tu ? » | Restaurer = lumière verte, horloge arrêtée · payer = horloge à 0, lumière rouge |
| 8:00–10:00 | — | Débrief | Retient 3 leçons | Le faux mail se repérait · on ne négocie pas · la sauvegarde sauve la banque | Remise à zéro en moins d'1 min |

Pas de traître, pas de SIEM en direct, vocabulaire simple, rien d'effrayant.

## 5. Livrables par pôle

Chaque étape de la Formation a besoin d'une **fiche de mission** (Red) et d'une **fiche de réponse** (SOC), testables en moins de 20 min par quelqu'un qui ne les a pas écrites.

| Pôle | Formation 4 h | JPO 10 min | Dossier |
| --- | --- | --- | --- |
| **Narratif** (Yamao, Noé) | Trame des 4 actes · arbre de décision maître · fiches de rôle secrètes sans vrai nom · 3 indices par traître · répliques de Naoriste par palier · guide du game master · fiche white team | Script de l'animateur · 3 leçons · répliques tout public | `narratif/` |
| **Red** (Victor, Van, Kilian) | Kill chain des 12 étapes · 12 fiches de mission apprenant · surface OSINT fictive · mail de phishing + page de capture | Faux mail affichable + identifiant volé · note FAX tout public | `attaque/` |
| **SOC** (Séverin, Arsène) | Une règle Elastic Security par étape détectable, avec sa fenêtre par acte · fiches de réponse SOC A et SOC B · mauvaise config du SIEM · arbre Blue (±5 min) | Un écran « alerte » lisible par un enfant | `soc/` |
| **Infra** (Alexandre, Adrian, Tony) | `vms.yml` selon le budget 2.1 · DMZ · Internet simulé · port mal configuré de l'étape 5 · VLAN Red · sauvegarde restaurable en 10 min · snapshots (rollback ≤ 15 min) · ghost agents (dont le clic phishing) · moteur CWR (horloge 3:00:00, MQTT) | Mode `jpo` : horloge 10 min, sauts au bouton, décision Payer / Restaurer, reset ≤ 1 min | `infra/`, `ghost-agents/` |
| **Fake data** (Kilian, avec Tony) | Faux employés, mails, documents (dont la procédure de sauvegarde), logs · chatbot : 8 refus + phrase-signature | 3 ou 4 refus tout public | `fake-data/` |

## 6. Points encore ouverts (décision du lead)

1. Séparation du Red sur le Wi-Fi : réseau « CWR-Red », filaire ou règles par adresse.
2. Deuxième serveur ou non (sans lui : 2 postes Windows, 0 Go de marge).
3. Horaires exacts de la séance 4 et présence d'Alexandre sur site.
4. Nombre d'apprenants par Formation et de traîtres si une équipe SOC a moins de 4 joueurs.
5. Pas de l'horloge (sauts de 1 h, ±5 min) : à confirmer après le test chronométré du 6 janvier.
