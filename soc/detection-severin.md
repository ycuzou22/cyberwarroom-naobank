
# Séverin – Référent SOC

# Tâche 1 : Ce que le SOC doit détecter

Identification des traces laissées par les différentes étapes de l'attaque contre Nao Bank et où le SOC peut les observer.

## 1. Tableau de détection SOC

| # | Tactique / Technique (ID) | Action Red | Trace à détecter côté SOC | Source de détection | Détectable ? |
|---:|---|---|---|---|---|
| 1 | Reconnaissance — Gather Org Info / Identities (T1591, T1589) | Collecte d'informations publiques : employés, adresses e-mail et modèles Microsoft 365 exposés. | Pas de trace directe dans le SI si la collecte est réalisée depuis l'extérieur. Le SOC peut surveiller les mentions de la marque, les informations exposées et les alertes de veille CTI. | Veille CTI, alertes sur les mentions de la marque. Éventuellement IDS et journaux réseau si la reconnaissance provient d'une machine surveillée. | Non, pas directement dans le SI. Veille CTI uniquement. |
| 2 | Reconnaissance — Active Scanning (T1595) | Scan Nmap et NSLookup pour établir une cartographie du réseau et identifier les ports ouverts. | Multiplication des tentatives de connexion vers plusieurs adresses IP et plusieurs ports dans un intervalle de temps court. Requêtes DNS inhabituelles et reconnaissance répétée des services. | Journaux pare-feu, IDS/IPS, Wazuh/SIEM. | Oui, si les journaux réseau sont collectés. |
| 3 | Resource Development — Establish/Compromise Accounts (T1585, T1586) | Création ou compromission de comptes et préparation du kit de phishing imitant le portail Microsoft 365. | Aucune trace directe dans le SI de Naobank lorsque cette préparation est réalisée sur l'infrastructure de l'attaquant. | Hors périmètre de détection interne. Veille externe éventuellement. | Non, activité réalisée sur l'infrastructure de l'attaquant. |
| 4 | Initial Access — Phishing (T1566.001 / T1566.002) | Envoi d'un e-mail de phishing pour capturer les identifiants Microsoft 365. | Réception d'e-mails suspects, présence de liens ou pièces jointes inhabituels, signalement par un utilisateur et clic sur une URL suspecte. | Audit M365, messagerie, passerelle anti-phishing, Wazuh/SIEM. | Oui, avec les journaux de messagerie et les événements de sécurité. |
| 5 | Initial Access — Valid Accounts (T1078) | La taupe utilise un compte interne fourni pour se connecter de manière anormale. | Connexion réussie depuis une géolocalisation inhabituelle, un appareil inconnu ou à un horaire inhabituel. Comparaison avec les habitudes du compte utilisateur. | UEBA, journaux d'authentification, audit M365 et Wazuh/SIEM. | Oui, grâce à l'UEBA ou à des règles de corrélation équivalentes. |
| 6 | Execution — Malicious File / Command (T1204, T1059) | Exécution d'une macro ou d'un script sur un poste compromis. | Lancement d'un processus suspect, exécution inhabituelle de PowerShell ou d'un interpréteur de commandes, processus enfant anormal ou exécution d'un script après ouverture d'un fichier suspect. | EDR, journaux système, télémétrie des processus et Wazuh/SIEM. | Oui, si les événements EDR ou les journaux de processus sont disponibles. |
| 7 | Persistence — Office Rules / OAuth App (T1137, T1098.003) | Création d'une règle de transfert de boîte mail ou ajout d'une application OAuth malveillante. | Création d'une règle de transfert vers une adresse externe, consentement OAuth inhabituel ou autorisation accordée à une application non approuvée. | Audit Microsoft 365, audit Entra ID et Wazuh/SIEM. | Oui, avec les journaux d'audit M365. |
| 8 | Defense Evasion — Impair/Disable Logging (T1562.008) | Tentative de coupure ou de désactivation de l'audit cloud. | Modification de la configuration de journalisation, désactivation d'un audit, arrêt d'un agent de collecte ou interruption anormale de la remontée des événements. | Wazuh/SIEM, audit M365, journaux système et surveillance des agents. | Oui, si les modifications de configuration et l'état des collecteurs sont surveillés. |
| 9 | Discovery — Account / Cloud Discovery (T1087, T1526) | Énumération des comptes administrateurs et des ressources de l'annuaire. | Pic de requêtes vers l'annuaire, recherches répétées de comptes, groupes, utilisateurs et ressources cloud. | Wazuh/SIEM, journaux d'annuaire, audit M365/Entra ID. | Oui, avec des règles de seuil et de corrélation. |
| 10 | Lateral Movement — Internal Spearphishing (T1534) | Envoi de mails internes de phishing depuis le compte compromis. | Volume anormal de mails internes, multiplication des destinataires, envoi inhabituel depuis un compte utilisateur compromis. | SIEM/Wazuh, journaux de messagerie et audit M365. | Oui, avec surveillance du volume et du comportement d'envoi. |
| 11 | Collection / Exfiltration — Email Collection (T1114), Exfil over Web (T1567) | Aspiration des boîtes mail sensibles et exfiltration des données vers un service externe. | Consultation massive de boîtes mail, accès inhabituel aux courriels sensibles, augmentation du volume de données sortantes et transfert vers une destination externe inhabituelle. | DLP, audit M365, proxy, pare-feu, journaux réseau et Wazuh/SIEM. | Oui, sous réserve de disposer des journaux DLP et réseau nécessaires. |
| 12 | Impact — Encrypt (T1486), Destroy (T1485), Network DoS (T1498), Account Removal (T1531) | Déclenchement du rançongiciel, du déni de service et de la suppression de comptes. | Modifications ou suppressions massives de fichiers, opérations de chiffrement, augmentation anormale du trafic réseau, indisponibilité des services et suppression ou désactivation de comptes. Corrélation des alertes pour déclencher le plan de reprise. | Wazuh/SIEM, EDR, FIM, IDS/IPS, pare-feu, supervision applicative et sauvegardes. | Oui, par corrélation de plusieurs événements de sécurité. |

## 2. Explication des étapes de la Kill Chain

### Étape 1 — Reconnaissance

La collecte d'informations publiques ne génère pas nécessairement de journaux dans le SI de Naobank. Le SOC peut néanmoins utiliser la veille CTI pour surveiller les mentions de la marque et les informations exposées.

### Étape 2 — Reconnaissance : Active Scanning (T1595)

Les attaquants utilisent Nmap et NSLookup pour scanner le réseau, identifier les machines accessibles, les ports ouverts et les services disponibles.

Le SOC doit surveiller les connexions inhabituelles vers plusieurs adresses IP et ports dans un court intervalle de temps.

### Étape 3 — Resource Development

Cette étape concerne la préparation des ressources de l'attaquant, notamment la création ou la compromission de comptes et la préparation du kit de phishing.

Elle se déroule sur l'infrastructure de l'attaquant et reste donc hors du périmètre de détection directe du SOC de Naobank.

### Étape 4 — Initial Access : Phishing (T1566.001 / T1566.002)

Les attaquants envoient des e-mails de phishing pour inciter les utilisateurs à cliquer sur un lien ou à ouvrir une pièce jointe malveillante.

Le SOC doit surveiller les e-mails suspects, les clics sur les liens et les éventuels signalements des utilisateurs.

### Étape 5 — Valid Accounts : défi T1 (T1078)

La taupe dispose d'un compte interne valide. Le SOC doit repérer les connexions inhabituelles en analysant :

- L'heure de connexion.
- La géolocalisation et l'adresse IP.
- L'appareil utilisé.
- Les habitudes du compte.

La détection repose sur l'UEBA. Comme Wazuh ne dispose pas d'un moteur UEBA natif complet, elle pourra être simulée par des règles de corrélation.

### Étape 6 — Execution : Malicious File / Command (T1204, T1059)

Les attaquants exécutent une macro ou un script sur un poste compromis afin de lancer des commandes malveillantes.

Le SOC doit surveiller l'exécution de processus suspects, notamment PowerShell, les scripts et les macros inhabituelles, à partir des alertes EDR.

### Étape 7 — Persistence : Office Rules / OAuth App (T1137, T1098.003)

Les attaquants cherchent à maintenir leur accès en créant une règle de transfert de boîte mail ou en autorisant une application OAuth malveillante.

Le SOC doit surveiller ces deux activités à partir des journaux d'audit Microsoft 365 et Entra ID.

### Étape 8 — Defense Evasion : Impair/Disable Logging (T1562.008)

Les attaquants tentent de désactiver ou de modifier la journalisation afin de réduire leur visibilité dans le SIEM.

Le SOC doit surveiller les modifications de configuration, la désactivation des audits et les interruptions de collecte des journaux.

### Étape 9 — Discovery : Account / Cloud Discovery (T1087, T1526)

Les attaquants recherchent les comptes administrateurs, les utilisateurs et les ressources disponibles dans l'environnement cloud.

Le SOC doit surveiller les pics de requêtes vers l'annuaire et les tentatives inhabituelles d'énumération des comptes.

### Étape 10 — Lateral Movement : Internal Spearphishing (T1534)

Les attaquants utilisent un compte compromis pour envoyer des e-mails de phishing à d'autres collaborateurs.

Le SOC doit surveiller les volumes anormaux de mails internes et les comportements inhabituels des comptes expéditeurs.

### Étape 11 — Collection / Exfiltration (T1114, T1567)

Les attaquants cherchent à collecter les informations contenues dans les boîtes mail sensibles, puis à les transférer vers un service externe.

Le SOC doit surveiller les accès massifs aux courriels et les volumes inhabituels de données sortantes, notamment grâce à la DLP.

### Étape 12 — Impact (T1486, T1485, T1498, T1531)

Les attaquants déclenchent les impacts finaux : chiffrement ou destruction de fichiers, déni de service et suppression de comptes.

Le SOC doit corréler les alertes pour identifier l'incident, limiter sa propagation et déclencher le plan de reprise avec l'équipe responsable des sauvegardes.

## 3. Détection des impacts finaux

| Impact final | Trace que le SOC doit détecter | Où consulter les traces ? |
|---|---|---|
| Saturation du dashboard SIEM | Accumulation des alertes, augmentation du nombre d'événements et ralentissement de l'affichage. | Dashboard Wazuh et journaux du serveur SIEM. |
| DoS (déni de service) | Augmentation anormale du trafic réseau, multiplication des requêtes et indisponibilité des services. | Pare-feu, logs réseau et supervision des services. |
| Ransomware / chiffrement | Modifications massives de fichiers, événements de chiffrement simulé et indisponibilité de fichiers. | Journaux système, FIM et alertes SIEM. |

## 4. Étapes difficiles ou impossibles à détecter directement

- **Étape 1 — OSINT :** les recherches effectuées sur les informations publiques ne sont pas visibles dans le SIEM de la banque.
- **Étape 1 — Consultation d'un profil LinkedIn :** aucune trace directe dans le réseau interne de la banque.
- **Étape 3 — Préparation du phishing à l'extérieur :** le SOC ne peut pas observer directement la création du mail.

# Tâche 2 : Définir la mauvaise configuration du SIEM

**Mauvaise configuration retenue :** une règle de détection des connexions suspectes à Microsoft 365 est désactivée.

- **Situation initiale :** le SIEM reçoit les journaux de connexion Microsoft 365, mais la règle permettant de détecter les connexions depuis des pays inhabituels est désactivée.
- **Comment les joueurs peuvent le découvrir :** ils constatent que plusieurs connexions suspectes apparaissent dans les journaux, mais aucune alerte n'est générée dans le SIEM.
- **Comment corriger le problème :** vérifier la configuration de la règle, la réactiver et effectuer un test avec des événements fictifs pour confirmer que l'alerte fonctionne.

**Intérêt dans le scénario :** les joueurs doivent comprendre que l'absence d'alerte ne signifie pas forcément l'absence d'une attaque.

## Rattachement au référentiel Blackout

La mauvaise configuration retenue concerne la désactivation de la règle Microsoft 365 permettant de détecter une connexion depuis un pays inhabituel. Cette règle est directement associée à :

- **Étape 5 :** Valid Accounts (T1078).
- **Défi T1 :** la taupe utilise un compte interne valide.
- **Conséquence :** une connexion suspecte peut être enregistrée dans les journaux sans générer l'alerte attendue dans le SIEM.

Le laboratoire étant isolé, les journaux Microsoft 365 seront simulés puis injectés dans Wazuh.

Pour vérifier cette mauvaise configuration, il faudra réaliser deux tests :

1. Injecter un faux événement de connexion depuis un pays inhabituel avec la règle activée et vérifier que l'alerte apparaît.
2. Désactiver la règle, réinjecter le même événement et vérifier que l'alerte attendue ne se déclenche plus.

La leçon à faire comprendre aux joueurs est simple : **l'absence d'alerte ne signifie pas l'absence d'attaque.**

# Tâche 3 : Relecture du travail d'Arsène

| Règle d'Arsène | Étape du scénario | Évaluation | Remarque |
|---|---|---|---|
| Phishing | Étape 3 – Phishing – Envoi des messages simulés | À préciser | La règle est pertinente, mais il faut préciser les événements surveillés : réception du mail, présence d'un lien suspect, clic de l'utilisateur ou signalement du mail. |
| Scan réseau | Étape 4 – Scan réseau – Reconnaissance du réseau de laboratoire | À conserver | Le seuil de plus de 20 tentatives vers plusieurs machines en moins d'une minute est concret. Il faudra vérifier qu'il correspond aux événements générés dans le laboratoire. |
| Ports ouverts | Étape 4 – Scan réseau | À corriger | La règle est trop générale. La présence d'un port ouvert n'est pas nécessairement suspecte. Il faut plutôt détecter des tentatives de connexion inhabituelles vers plusieurs ports ou services sensibles. |
| Compromission des comptes 365 | Étape 3 – Phishing | À corriger | La règle parle d'une connexion au serveur de sauvegarde. Elle ne correspond donc pas réellement à une détection de compromission Microsoft 365. |
| Compromission des mails | Étape 3 – Phishing | À conserver | La détection d'un accès inhabituel ou d'une lecture massive de courriels est pertinente après une compromission de compte. Il faut préciser les événements et les seuils surveillés. |
| Accès aux sauvegardes | Pas d'étape clairement identifiée | À vérifier | La règle est identique à celle de la compromission des comptes 365. Elle peut être conservée si le scénario prévoit réellement une tentative d'accès aux sauvegardes, mais ce point n'est pas décrit explicitement dans le scénario fourni. |

## Ce qu'il faut ajouter

| Détection à ajouter | Étape du scénario | Événements à surveiller |
|---|---|---|
| Élévation de privilèges | Étape 5 – Élévation de privilèges simulée | Tentatives d'utilisation de sudo, modification des droits et obtention de privilèges administrateur. |
| Modifications ou suppressions massives de fichiers | Étape 6 – Destruction de données simulée | Modifications et suppressions inhabituelles de fichiers, notamment dans les répertoires surveillés. |
| Saturation du tableau de bord SIEM | Impact final | Accumulation importante d'événements et d'alertes, ralentissement de l'affichage et difficulté de traitement. |
| Déni de service (DoS) | Impact final / étape de scan réseau selon le déroulement du scénario | Augmentation anormale du trafic et indisponibilité éventuelle d'un service. |
| Activité de type ransomware / chiffrement | Impact final annoncé dans le compte à rebours | Modifications massives de fichiers et événements de chiffrement simulés. |
