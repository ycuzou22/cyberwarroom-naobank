# Kill chain – Naobank

## 1. Tableau récapitulatif

| # | Étape | Outil | Technique MITRE ATT&CK (ID) | Résultat | Durée | Trace attendue côté SOC |
|---:|---|---|---|---|---:|---|
| 1 | **OSINT** – Ciblage de Laurent Marchand, Nicolas Favre et Sophie Delmas | SpiderFoot OSS | Search Open Websites (T1593) / Gather Victim Identity Information (T1589) | Collecte d'informations publiques et identification de Julien Perrin et Marie Lefèvre comme cibles potentielles | 8 min | Aucune trace directe si la collecte est réalisée depuis l'extérieur. Une éventuelle reconnaissance depuis une machine surveillée pourrait apparaître dans les journaux réseau. |
| 2 | **Préparation des e-mails de phishing** – Création de faux messages Microsoft 365 usurpant l'identité de Laurent Marchand | GoPhish + Mailpit | Impersonation (T1656) | Création des messages personnalisés destinés à Julien Perrin et Marie Lefèvre | 5 min | Journaux de préparation et d'envoi de la campagne dans GoPhish et Mailpit. Pas nécessairement de trace dans le SIEM de Naobank avant l'envoi. |
| 3 | **Phishing** – Envoi des messages à Julien Perrin et Marie Lefèvre. Élodie Garnier reçoit un message de test pour vérifier sa vigilance | GoPhish + Mailpit | Spearphishing Link (T1566.002) | Enregistrement des ouvertures, clics et signalements. Déclenchement de la simulation de compromission | 7 min | Réception d'e-mails suspects, clic sur une URL inhabituelle et éventuel signalement par Élodie Garnier. |
| 4 | **Compromission du compte Microsoft 365** de Julien Perrin avec les identifiants fictifs récupérés | Environnement Microsoft 365 de test | Valid Accounts: Cloud Accounts (T1078.004) | Accès simulé à la boîte mail et possibilité d'effectuer des actions avec le compte compromis | 5 min | Connexion inhabituelle, authentification réussie depuis un appareil ou une adresse IP inattendue, consultation de la boîte mail dans les journaux d'audit. |
| 5 | **Prise de contrôle simulée du poste PC-EMP-XX** de Julien Perrin | Outil d'accès à distance simulé | Remote Access Software (T1219) | Obtention d'un point d'appui dans le VLAN PROD depuis le poste employé | 5 min | Exécution d'un outil d'accès distant, création d'une session inhabituelle et connexions réseau associées sur le poste. |
| 6 | **Scan réseau** depuis le poste compromis | Nmap | Network Service Discovery (T1046) | Identification des machines accessibles, des ports ouverts et des services présents, notamment SSH (port 22) | 5 min | Multiplication des connexions vers différentes adresses IP et différents ports, visible dans les journaux du pare-feu ou de l'IDS. |
| 7 | **Élévation de privilèges simulée** sur une machine de laboratoire vulnérable | Atomic Red Team | Exploitation for Privilege Escalation (T1068) | Simulation d'une élévation de privilèges et génération d'événements détectables dans le SIEM | 15 min | Exécution d'un processus suspect, tentative d'exploitation et changement inhabituel de privilèges dans les journaux système. |
| 8 | **Accès aux données sensibles** présentes sur les machines de test | Script de simulation | Data from Local System (T1005) | Accès simulé à des fichiers et données fictifs de Naobank | 5 min | Accès inhabituel à des fichiers sensibles, lecture de nombreux fichiers et événements d'accès aux ressources surveillées. |
| 9 | **Atteinte aux sauvegardes** – Simulation d'une tentative de suppression ou de neutralisation des sauvegardes | Script Python | Inhibit System Recovery (T1490) | Simulation d'une indisponibilité des sauvegardes de test | 5 min | Tentative de suppression ou de modification des sauvegardes, arrêt inhabituel d'un service ou échec d'une tâche de sauvegarde. |
| 10 | **Impacts finaux** – Déclenchement simulé d'un rançongiciel et d'un déni de service | Scripts Python de simulation | Data Encrypted for Impact (T1486) / Network Denial of Service (T1498) | Modification de fichiers factices et simulation d'une indisponibilité de service | 0 min au déclenchement | Modifications massives de fichiers, hausse inhabituelle des opérations d'écriture et alertes de disponibilité réseau ou applicative. |

## 2. Conséquence sur le dashboard du SIEM

Les attaquants simulent plusieurs activités simultanées :

- Tentatives de connexion inhabituelles sur plusieurs comptes.
- Multiplication des événements d'authentification SSH.
- Détection de modifications massives de fichiers.
- Augmentation des alertes liées au trafic réseau.
- Multiplication des événements liés aux accès aux ressources sensibles.

Le SIEM reçoit tous ces événements et les transforme en alertes.

### Conséquence sur le dashboard

- Accumulation des alertes.
- Augmentation du nombre d'événements à traiter.
- Ralentissement de l'affichage.
- Difficulté pour la Blue Team à identifier les incidents prioritaires.

## 3. Compte à rebours final – 10 / 5 / 0 minutes

| Palier | Déclencheur (étape de la kill chain) | Ce qui se passe | Ce que la Blue Team peut encore faire |
|---|---|---|---|
| **10 min** | Étape 7 : élévation de privilèges réussie | Annonce de la compromission d'un compte à privilèges. Le compte à rebours commence. | Isoler le poste compromis, désactiver le compte compromis et bloquer les connexions suspectes. |
| **5 min** | Étape 9 : accès au serveur de sauvegarde ou tentative de neutralisation des sauvegardes | Dernier avertissement : les sauvegardes sont menacées et le rançongiciel est annoncé comme prêt à être déclenché. | Isoler le serveur de sauvegarde, couper les flux suspects et protéger les sauvegardes restantes. |
| **0 min** | Fin du compte à rebours après l'étape 9 | Déclenchement des impacts simulés : chiffrement des fichiers factices et déni de service. | Trop tard dans le scénario : les impacts sont déclenchés. La Blue Team doit alors contenir l'incident et engager la procédure de reprise. |
