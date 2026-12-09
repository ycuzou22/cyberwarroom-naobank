# Cyber War Room — Cap du projet

> Ce fichier est la **référence** de l'agent `directeur-projet`.
> Tout écart entre le travail réel et ce document est signalé comme une dérive.
> Seul le lead (Yamao) modifie ce fichier.

## 1. Vision (2-3 phrases)

La Cyber War Room est une salle de crise cyber où l'on vit « Opération Blackout » : la néobanque fictive Nao Bank attaquée par le collectif hacktiviste Naoriste, avec horloge, écrans, téléphone, FAX et chatbot qui réagissent à l'attaque, dans une ambiance jazz et lumière tamisée.
Elle sert à deux publics : les apprenants cyber d'Ynov, en Formation de 4 h (2 SOC dont des traîtres, 1 équipe Red), et le grand public des JPO, en expérience de 10 min.
Objectif : un scénario crédible et jouable, assez solide pour devenir le scénario par défaut des CWR du réseau Ynov.

## 2. Objectifs mesurables

| # | Objectif | Critère de réussite | Échéance |
|---|----------|---------------------|----------|
| O1 | Formation 4 h jouable de bout en bout | Une session complète avec 12 apprenants tient en 4 h ou moins : les 12 étapes sont jouées, le score est calculé, le débrief est fait | 2027-03-31 |
| O2 | JPO 10 min jouable en enchaînement | 6 groupes par heure, remise à zéro en moins d'1 min, testée avec au moins 10 visiteurs extérieurs au projet | 2027-03-10 |
| O3 | Labo déployable et restaurable | Ansible redéploie tout le labo en une commande ; rollback des snapshots en 15 min maximum entre deux sessions | 2027-03-10 |
| O4 | Détection complète | Une règle Elastic Security par étape détectable (8), chacune testée sur des logs rejoués, avec sa fenêtre par acte | 2027-01-27 |
| O5 | Budget matériel tenu | 27 Go de RAM maximum, aucun DDoS ni wiper réel, exfiltration plafonnée à 200 Mo, aucune coupure du labo pendant une session | Contrôlé à chaque jalon |
| O6 | Kit transmissible aux autres campus | Guide du game master, runbooks, fiches de mission et de réponse, playbooks ATT&CK et dataset de fake data, tous dans le dépôt | 2027-05-12 |
| O7 | Réussir l'oral final Ydays | Démo live de l'acte 1 + extrait JPO, scénario candidat au prix du meilleur scénario | 2027-05-13 |

## 3. Jalons

| Jalon | Contenu attendu | Date | Statut |
|-------|-----------------|------|--------|
| J1 — Acte 1 jouable | OSINT → scan externe → phishing → clic du ghost agent → détection par le SOC, testé en interne et chronométré (séance 4) | 2027-01-06 | en cours |
| J2 — Actes 1 et 2 répétés | Acte 1 corrigé + acte 2 joués avec 2 ou 3 testeurs extérieurs, remise à zéro mesurée (séance 5) | 2027-01-07 | à faire |
| J3 — MVP Formation | Actes 1 à 4 jouables en interne, traîtres et démasquage compris, score calculé | 2027-01-27 | à faire |
| J4 — JPO complète | Script de l'animateur, contenus tout public, services de la salle pilotés par MQTT, enchaînement des visiteurs testé | 2027-03-10 | à faire |
| J5 — Formation pilote | Première Formation 4 h avec de vrais apprenants, retours collectés | 2027-03-31 | à faire |
| J6 — Version de production | Corrections du pilote intégrées, kit complet dans le dépôt | 2027-04-21 | à faire |
| J7 — Recette | Répétition générale de la démo, préparation de l'oral | 2027-05-12 | à faire |
| Soutenance YDays | Démo + évaluation | 2027-05-13 | à faire |

## 4. Hors périmètre (non-objectifs)

- Aucune action hors du labo isolé : pas d'Internet pour les joueurs pendant le jeu, pas de cible réelle.
- Aucun vrai nom, aucune vraie donnée, aucune IP publique, aucun secret dans le dépôt. Les fiches de traître ne portent le nom d'aucun membre de l'équipe.
- Pas de DDoS ni de wiper réels : ils sont simulés.
- Pas de vrai Microsoft 365 ni d'application OAuth : un webmail Nao Bank les remplace.
- Pas d'OpenBAS ni de Caldera : l'attaque est jouée par des humains.
- Pas de deuxième SIEM : Elastic seulement.
- Pas de deux SOC en compétition sur deux copies du labo, ni de 3e poste Windows, tant qu'il n'y a pas de deuxième serveur.
- Pas de longues cinématiques ni de vidéos générées par IA : le jouable passe avant le spectaculaire.
- Pas de demande de rançon négociable dans le narratif : Naoriste est hacktiviste, il ne négocie pas.

## 5. Choix techniques figés

- Stack : Proxmox VE · pfSense (routage entre VLAN) · Elastic (SIEM, Kibana, Elastic Security) · serveurs Linux en conteneurs LXC (mail + webmail, fichiers, sauvegarde, site public, Internet simulé) · 2 postes Windows en clones liés · ghost agents GHOSTS (Python) · Ansible · bus MQTT pour l'horloge et les services de la salle · documentation en Markdown.
- Hébergement / infra : serveur mini-PC du campus (Ryzen 7 5825U, 32 Go dont ≈ 27 Go utilisables, NVMe 466 Go) · VLAN PROD, SRV, BACKUP, SOC, ATTAQUANT + DMZ + « Internet simulé » · Wi-Fi CWR (équipe, régie) et CWR-Player (joueurs) · routeur 5G réservé à l'équipe, coupé pour les joueurs pendant le jeu · le Red joue sur ses propres PC (Kali).
- Scénario : Opération Blackout · kill chain de 12 étapes mappée MITRE ATT&CK · Formation 4 h en 4 actes, horloge 3:00:00 avec sauts à 2:00 et 1:00, ±5 min · JPO 10 min, horloge 10 → 5 → 0 · SOC A Détection + SOC B Réponse, 1/4 de traîtres, Red 4/4 attaquants.
- Conventions : commits `[TAG] description` ([ADD], [DEL], [FIX], [MERGE]…), une PR par fonctionnalité, vers `main` protégée, branches `pôle/sujet`, fichiers rangés dans le dossier de leur pôle.

## 6. Règles de priorisation

1. Ce qui débloque un autre membre passe en premier.
2. Sécurité avant fonctionnalité (c'est une war room cyber).
3. Ce qui rend le prochain jalon jouable passe avant le reste : un acte qui tourne vaut mieux que deux actes à moitié écrits.
4. Le budget matériel est une limite dure : une nouvelle machine ou un nouveau service doit tenir dans les 27 Go, ou libérer de la place ailleurs.
5. Ce qui contredit le cahier des charges v2 ou Opération Blackout est une dérive, même si c'est bien fait.
6. Un livrable n'existe que lorsqu'il est fusionné dans `main` par une PR relue.