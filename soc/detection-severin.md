
# Séverin – Référent SOC

# Tâche 1 : Ce que le SOC doit détecter

Identification des traces laissées par les différentes étapes de l'attaque contre Nao Bank et où le SOC peut les observer.

## 1. Tableau de détection SOC

> Aligné sur les 12 étapes du cahier des charges v2 (Formation 4 h). SIEM : **Elastic** (Kibana, Elastic Security). Pas de Microsoft 365 dans le labo isolé : la messagerie est le webmail de Nao Bank (logs du serveur mail). **Formation uniquement** : en JPO, il n'y a pas de SIEM en direct, seulement un écran « alerte » rejoué.

| # | Étape (ATT&CK) | Action Red | Trace à détecter côté SOC | Source | Détectable ? | Fenêtre (acte) |
|---|---|---|---|---|---|---|
| 1 | OSINT (T1591, T1589) | Collecte d'informations publiques : site, faux profils d'employés, fuite publiée | Pas de trace directe dans le SI ; seulement la consultation du site public | Logs du site public (DMZ), veille CTI | Partiellement | Acte 1 (0:20–0:40) |
| 2a | Scan externe (T1595) | Nmap et NSLookup sur la DMZ | Nombreuses tentatives vers plusieurs ports en peu de temps | Logs pfSense → Elastic | Oui | Acte 1 (0:40–0:45) |
| 3 | Phishing (T1566) | Mail piégé imitant le portail webmail de Nao Bank | Mail suspect reçu, lien externe, clic de l'utilisateur (ghost agent), signalement | Logs du serveur mail, Elastic Agent du poste | Oui | Acte 1 (0:45–0:50) |
| 4 | Accès initial et exécution (T1078, T1204, T1059) | Connexion avec les identifiants volés (ou compte fourni par le traître B), script sur le poste | Connexion à un horaire ou depuis une adresse inhabituels ; processus suspect (PowerShell, script) | Logs d'authentification, Elastic Agent (processus) | Oui (règles de corrélation à la place d'un UEBA) | Acte 2 (0:50–1:05) |
| 2b | Scan interne (T1046, T1087) | Depuis le poste compromis : ports internes, annuaire, comptes admin | Connexions vers de nombreuses machines internes ; pic de requêtes vers l'annuaire | Logs pfSense entre VLAN, logs de l'annuaire | Oui | Acte 2 (1:05–1:20) |
| 5 | Mauvaise config et élévation (T1068) | Exploitation du port mal configuré prévu par l'Infra | Connexion au service exposé, élévation de privilèges (sudo, ajout aux administrateurs) | Logs système → Elastic | Oui | Acte 2 (1:20–1:40) |
| 6 | Persistance (T1137) | Règle de transfert automatique dans le webmail | Création d'une règle de transfert vers une adresse externe | Logs du serveur mail | Oui | Acte 3 (1:50–2:05) |
| 7 | Évasion (T1562) | Tentative de couper la journalisation | Arrêt de l'Elastic Agent, trou dans la remontée des logs, modification de l'audit | État des agents dans Kibana (Fleet), logs système | Oui | Acte 3 (2:05–2:15) |
| 8 | Latéralisation (T1534, T1021) | Mail interne piégé, accès au serveur de fichiers | Volume anormal de mails internes depuis un compte ; connexion SMB/RDP inhabituelle | Logs du serveur mail, logs pfSense et Samba | Oui | Acte 3 (2:15–2:35) |
| 9 | Collecte et exfiltration (T1114, T1567) | Copie de 200 Mo de mails et documents vers l'Internet simulé | Accès massif aux boîtes et partages ; volume sortant anormal | Logs pfSense (volume), logs Samba et mail | Oui | Acte 3 (2:35–2:50) |
| 10 | Atteinte aux sauvegardes (T1490) | Suppression ou chiffrement des sauvegardes | Accès anormal au serveur de sauvegarde, suppression de fichiers de sauvegarde | Logs du serveur de sauvegarde, FIM (intégrité des fichiers) | Oui | Acte 4 (2:50–3:05) |
| 11 | Impact (T1486, T1485, T1498, T1531) | Rançongiciel sur le partage de fichiers, verrouillage des comptes ; wiper et DDoS simulés | Modifications massives de fichiers, comptes désactivés, alertes en rafale | FIM, logs d'authentification, corrélation dans Elastic Security | Oui (par corrélation) | Acte 4 (3:05–3:15) |
| 12 | Reprise (RTO 10 min) | — | Retour à la normale après restauration | Kibana, supervision des services | — (vérification) | Acte 4 (3:15–3:25) |

## 2. Points d'attention par étape

- **Étape 1** : la recherche OSINT elle-même n'est pas visible dans le SI. Seule la consultation du site public de la DMZ laisse des traces.
- **Étape 2a** : le traître A peut classer l'alerte en faux positif ; prévoir une double lecture.
- **Étape 3** : la cible est le webmail de Nao Bank. Le clic est simulé par un ghost agent.
- **Étape 4** : Elastic n'a pas d'UEBA natif complet ; la connexion anormale est détectée par des règles de corrélation (horaire, adresse, appareil). C'est aussi l'étape où le traître B peut fournir un compte valide (défi T1).
- **Étape 7** : surveiller l'état des agents dans Fleet : un agent qui ne remonte plus est un signal en soi.
- **Étape 9** : le jeu de données exfiltré est plafonné à 200 Mo ; le volume sortant reste détectable dans les logs du pare-feu.
- **Étape 11** : le DDoS et le wiper sont simulés (logs injectés). Seul le rançongiciel est réel, sur le partage de test.

## 3. Détection des impacts finaux

| Impact final | Trace que le SOC doit détecter | Où consulter les traces ? |
|---|---|---|
| Saturation du dashboard SIEM | Accumulation des alertes, augmentation du nombre d'événements et ralentissement de l'affichage. | Kibana et journaux du serveur SIEM. |
| DoS (déni de service, simulé) | Logs injectés : augmentation du trafic et indisponibilité du site public. | Pare-feu, logs réseau et supervision des services. |
| Ransomware / chiffrement | Modifications massives de fichiers, événements de chiffrement simulé et indisponibilité de fichiers. | Journaux système, FIM et alertes SIEM. |

## 4. Étapes difficiles ou impossibles à détecter directement

- **Étape 1 — OSINT :** les recherches effectuées sur les informations publiques ne sont pas visibles dans le SIEM de la banque.
- **Étape 1 — Consultation d'un profil LinkedIn :** aucune trace directe dans le réseau interne de la banque.
- **Étape 3 — Préparation du phishing à l'extérieur :** le SOC ne peut pas observer directement la création du mail.

# Tâche 2 : Définir la mauvaise configuration du SIEM

**Mauvaise configuration retenue :** une règle de détection des connexions suspectes est désactivée dans Elastic Security.

- **Situation initiale :** le SIEM reçoit les journaux de connexion (webmail et postes), mais la règle permettant de détecter les connexions depuis une adresse ou à un horaire inhabituels est désactivée.
- **Comment les joueurs peuvent le découvrir :** ils constatent que plusieurs connexions suspectes apparaissent dans les journaux, mais aucune alerte n'est générée dans le SIEM.
- **Comment corriger le problème :** vérifier la configuration de la règle, la réactiver et effectuer un test avec des événements fictifs pour confirmer que l'alerte fonctionne.

**Intérêt dans le scénario :** les joueurs doivent comprendre que l'absence d'alerte ne signifie pas forcément l'absence d'une attaque.

## Rattachement au référentiel Blackout

La mauvaise configuration retenue concerne la désactivation de la règle permettant de détecter une connexion inhabituelle. Cette règle est directement associée à :

- **Étape 4 :** accès initial avec un compte valide (T1078).
- **Défi T1 :** la taupe utilise un compte interne valide.
- **Conséquence :** une connexion suspecte peut être enregistrée dans les journaux sans générer l'alerte attendue dans le SIEM.

Le laboratoire étant isolé, les journaux de connexion inhabituels seront simulés puis injectés dans Elastic.

Pour vérifier cette mauvaise configuration, il faudra réaliser deux tests :

1. Injecter un faux événement de connexion depuis un pays inhabituel avec la règle activée et vérifier que l'alerte apparaît.
2. Désactiver la règle, réinjecter le même événement et vérifier que l'alerte attendue ne se déclenche plus.

La leçon à faire comprendre aux joueurs est simple : **l'absence d'alerte ne signifie pas l'absence d'attaque.**

# Tâche 3 : Relecture du travail d'Arsène

| Règle d'Arsène | Étape du scénario | Évaluation | Remarque |
|---|---|---|---|
| Phishing | Étape 3 – Phishing | À préciser | La règle est pertinente, mais il faut préciser les événements surveillés : réception du mail, présence d'un lien suspect, clic de l'utilisateur ou signalement du mail. |
| Scan réseau | Étapes 2a et 2b – Scans externe et interne | À conserver | Le seuil de plus de 20 tentatives vers plusieurs machines en moins d'une minute est concret. Il faudra vérifier qu'il correspond aux événements générés dans le laboratoire. |
| Ports ouverts | Étape 2b – Scan interne | À corriger | La règle est trop générale. La présence d'un port ouvert n'est pas nécessairement suspecte. Il faut plutôt détecter des tentatives de connexion inhabituelles vers plusieurs ports ou services sensibles. |
| Compromission des comptes webmail | Étape 4 – Accès initial | À corriger | La règle parle d'une connexion au serveur de sauvegarde. Elle ne correspond donc pas réellement à une détection de compromission du webmail. |
| Compromission des mails | Étape 9 – Collecte | À conserver | La détection d'un accès inhabituel ou d'une lecture massive de courriels est pertinente après une compromission de compte. Il faut préciser les événements et les seuils surveillés. |
| Accès aux sauvegardes | Étape 10 – Atteinte aux sauvegardes | À vérifier | La règle est identique à celle de la compromission des comptes webmail. Elle peut être conservée si le scénario prévoit réellement une tentative d'accès aux sauvegardes, mais ce point n'est pas décrit explicitement dans le scénario fourni. |

## Ce qu'il faut ajouter

| Détection à ajouter | Étape du scénario | Événements à surveiller |
|---|---|---|
| Élévation de privilèges | Étape 5 – Mauvaise config et élévation | Tentatives d'utilisation de sudo, modification des droits et obtention de privilèges administrateur. |
| Modifications ou suppressions massives de fichiers | Étape 11 – Impact | Modifications et suppressions inhabituelles de fichiers, notamment dans les répertoires surveillés. |
| Saturation du tableau de bord SIEM | Impact final | Accumulation importante d'événements et d'alertes, ralentissement de l'affichage et difficulté de traitement. |
| Déni de service (DoS) | Impact final / étape de scan réseau selon le déroulement du scénario | Augmentation anormale du trafic et indisponibilité éventuelle d'un service. |
| Activité de type ransomware / chiffrement | Impact final annoncé dans le compte à rebours | Modifications massives de fichiers et événements de chiffrement simulés. |
