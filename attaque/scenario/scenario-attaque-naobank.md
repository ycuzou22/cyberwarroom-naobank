# Kill chain – Nao Bank (Formation 4 h)

> Aligné sur le cahier des charges v2 (§ 3.2) : 12 étapes, horloge **3:00:00** avec sauts à **2:00** (accès initial tenu 5 min sans détection) et à **1:00** (latéralisation réussie), **0** = impact. Pas de Microsoft 365 dans le labo isolé : la cible du phishing est le **webmail de Nao Bank**. Le Red joue depuis ses propres PC (VLAN 99), jamais vers le réseau du campus ni vers Internet. Les personnages cités sont fictifs.

## 1. Tableau récapitulatif

| Heure | # | Étape | Outil | Technique MITRE ATT&CK (ID) | Résultat attendu | Durée | Trace attendue côté SOC |
|---|---:|---|---|---|---|---:|---|
| 0:20–0:40 | 1 | **OSINT** : ciblage de Laurent Marchand, Nicolas Favre et Sophie Delmas | SpiderFoot OSS, site public de Nao Bank (DMZ) | Search Open Websites (T1593), Gather Victim Identity Information (T1589), Gather Victim Org Information (T1591) | 10 informations collectées ; Julien Perrin et Marie Lefèvre identifiés comme cibles | 20 min | Consultation du site public (logs DMZ) ; rien d'autre dans le SI |
| 0:40–0:45 | 2a | **Scan externe** de la DMZ | Nmap, nslookup | Active Scanning (T1595) | Services exposés de la DMZ repérés | 5 min | Nombreuses tentatives vers plusieurs ports (logs pfSense) |
| 0:45–0:50 | 3 | **Phishing** : faux portail webmail usurpant Laurent Marchand, envoyé à Julien Perrin et Marie Lefèvre ; Élodie Garnier reçoit un message de test | GoPhish + Mailpit (préparés avant la partie) | Spearphishing Link (T1566.002), Impersonation (T1656) | Un ghost agent clique et saisit ses identifiants | 5 min | Mail suspect, lien externe, clic, signalement éventuel |
| 0:50–1:05 | 4 | **Accès initial et exécution** : connexion au webmail et au poste PC-EMP-01 de Julien Perrin | Identifiants volés, script de simulation | Valid Accounts (T1078), User Execution (T1204), Command and Scripting Interpreter (T1059) | Point d'appui dans le VLAN 10 | 15 min | Connexion anormale, processus suspect (PowerShell, script) · **saut 3:00 → 2:00** si l'accès tient 5 min sans détection |
| 1:05–1:20 | 2b | **Scan interne** depuis le poste compromis | Nmap | Network Service Discovery (T1046), Account Discovery (T1087) | Machines, ports (dont SSH 22) et comptes admin repérés | 15 min | Connexions vers de nombreuses machines internes ; pic de requêtes vers l'annuaire |
| 1:20–1:40 | 5 | **Mauvaise config et élévation** sur le service mal configuré prévu par l'Infra | Atomic Red Team | Exploitation for Privilege Escalation (T1068) | Droits administrateur sur la machine | 20 min | Processus suspect, changement de privilèges dans les logs système |
| 1:40–1:50 | — | *Pause, horloge figée* | | | | 10 min | |
| 1:50–2:05 | 6 | **Persistance** : règle de transfert automatique dans le webmail de Julien Perrin | Interface du webmail | Office Application Startup / règles de messagerie (T1137), Email Forwarding Rule (T1114.003) | Copie des mails vers une adresse de l'Internet simulé | 15 min | Nouvelle règle de transfert dans les logs du serveur mail |
| 2:05–2:15 | 7 | **Évasion** : tentative de couper la journalisation | Script de simulation | Impair Defenses (T1562) | Trou dans la remontée des logs | 10 min | Elastic Agent silencieux (Fleet), audit arrêté |
| 2:15–2:35 | 8 | **Latéralisation** : mail interne piégé à Marie Lefèvre, accès au serveur de fichiers | Webmail compromis, SMB | Internal Spearphishing (T1534), Remote Services (T1021) | Accès au partage de SRV-FICHIERS | 20 min | Volume anormal de mails internes, connexion SMB inhabituelle · **saut 2:00 → 1:00** si réussi |
| 2:35–2:50 | 9 | **Collecte et exfiltration** de 200 Mo maximum | Script de simulation | Email Collection (T1114), Exfiltration Over Web Service (T1567), Data from Local System (T1005) | Données fictives copiées vers l'Internet simulé | 15 min | Accès massif aux fichiers, volume sortant anormal (pfSense) |
| 2:50–3:05 | 10 | **Atteinte aux sauvegardes** | Script Python | Inhibit System Recovery (T1490) | Sauvegardes de test supprimées ou chiffrées | 15 min | Accès anormal à SRV-SAUVEGARDE, suppression de fichiers de sauvegarde |
| 3:05–3:15 | 11 | **Impact** : rançongiciel sur le partage de test, verrouillage des comptes ; wiper et DDoS **simulés** (logs injectés) | Scripts Python de simulation | Data Encrypted for Impact (T1486), Data Destruction (T1485), Network Denial of Service (T1498), Account Access Removal (T1531) | Fichiers factices chiffrés, comptes verrouillés | 10 min | Modifications massives de fichiers (FIM), comptes désactivés, alertes en rafale · horloge à 0 si rien n'est contenu |
| 3:15–3:25 | 12 | **Reprise** (côté SOC) | — | — | Restauration en moins de 10 min (RTO) | 10 min | Retour à la normale |

## 2. Conséquence sur le dashboard du SIEM (Kibana)

Pendant les actes 3 et 4, le Red génère plusieurs activités simultanées :

- tentatives de connexion inhabituelles sur plusieurs comptes ;
- multiplication des événements d'authentification SSH ;
- modifications massives de fichiers ;
- hausse des alertes liées au trafic réseau ;
- accès répétés aux ressources sensibles.

Conséquences pour les SOC : accumulation des alertes, plus d'événements à traiter, affichage ralenti, difficulté à identifier les incidents prioritaires. C'est voulu : le SOC A doit trier et le SOC B prioriser.

## 3. Horloge et paliers (Formation)

| Horloge | Déclencheur (étape) | Ce qui se passe | Ce que les SOC peuvent encore faire |
|---|---|---|---|
| **3:00:00** | Début de l'acte 1 | L'horloge démarre après le brief | Surveiller, qualifier chaque détection (+5 min chacune, validée par la white team) |
| **2:00:00** | Étape 4 : accès initial tenu 5 min sans détection | Manifeste vidéo de Naoriste | Réinitialiser le mot de passe, isoler PC-EMP-01, bloquer les connexions suspectes |
| **1:00:00** | Étape 8 : latéralisation réussie | Message vocal et FAX de Naoriste ; les sauvegardes sont menacées | Isoler SRV-SAUVEGARDE, couper les flux sortants, protéger la copie hors ligne |
| **0:00:00** | Étape 11 non contenue | Impacts simulés déclenchés, lumières rouges | Contenir l'incident et restaurer dans le RTO de 10 min |

## 4. Version JPO (10 min)

En JPO, la kill chain n'est **pas jouée** : un rejeu de l'étape 3 (phishing) et de l'étape 11 (rançon) est montré au visiteur, avec une horloge 10 → 5 → 0 (voir cahier des charges v2, § 4).
