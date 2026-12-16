# Étude Comparative SIEM & Règles de Détection SOC — Nao Bank

> **Formation uniquement** (4 h maximum, horloge 3:00:00 avec sauts à 2:00 et 1:00). En JPO (10 min), pas de SIEM en direct.

## 1. Étude comparative des solutions SIEM

| Critères | Wazuh | ELK Stack (Elasticsearch, Logstash, Kibana) | OpenSearch |
| :--- | :--- | :--- | :--- |
| **Facilité d'installation** | **Élevée** : script tout-en-un rapide à déployer sur Ubuntu Server. | **Moyenne** : nécessite de configurer et relier chaque brique séparément. | **Moyenne** : déploiement plus complexe pour un périmètre réduit. |
| **Détections natives** | **Très riches** : plus de 3 000 règles intégrées (MITRE ATT&CK, FIM, brute-force). | **Limitées** : demande de créer ou importer la majorité des règles manuellement. | **Limitées** : règles de sécurité à bâtir ou adapter en grande partie. |
| **Empreinte matérielle** | **Légère** : fonctionne avec 4 vCPU, 8 Go RAM et 50 Go de disque. | **Lourde** : forte consommation de RAM sur la JVM (16 Go+ recommandés). | **Lourde** : gourmand en mémoire et ressources disque. |
| **Documentation & Communauté** | Très claire, orientée SOC opérationnel et cas d'usage PME/ETI. | Très vaste mais orientée observabilité / recherche générique. | Bonne documentation technique mais moins orientée SOC débutant. |

**Proposition du SOC (02/12/2026) :** Wazuh, pour sa rapidité de mise en œuvre et ses règles prêtes à l'emploi.

**Décision du lead (08/12/2026), en vigueur : Elastic.** Une pile Elastic (Elasticsearch, Kibana, Elastic Agent) est **déjà installée** sur le serveur du campus. Le serveur n'a qu'environ 27 Go de RAM utilisables et ne peut pas faire tourner deux SIEM. Elastic Security fournit des règles de détection préconstruites (mappées MITRE ATT&CK) qu'on active et qu'on adapte, ce qui compense en grande partie l'avantage « règles natives » de Wazuh. VM : `SIEM-ELASTIC` (VLAN 40, 4 vCPU, 8 Go, 60 Go). Les règles ci-dessous s'écrivent en règles Elastic Security (KQL ou EQL).

---

## 2. Règles de détection SOC alignées sur les 12 étapes (cahier des charges v2)

Fenêtres données sur l'horloge réelle de la Formation 4 h (acte 1 : 0:20–0:50, acte 2 : 0:50–1:40, acte 3 : 1:50–2:50, acte 4 : 2:50–3:25).

| Étape & MITRE | Fenêtre | Règle de détection (Elastic Security) | Condition de déclenchement | Criticité |
| :--- | :--- | :--- | :--- | :--- |
| **1 — OSINT (T1591, T1589)** | Acte 1 | Pas de règle SIEM | Hors SI ; seulement la consultation inhabituelle du site public (DMZ), en information. | Info |
| **2a — Scan externe (T1595)** | Acte 1 | Scan de ports depuis l'extérieur | Plus de 20 ports ou adresses distincts contactés par la même source en moins d'une minute (logs pfSense). | Moyen |
| **3 — Phishing (T1566)** | Acte 1 | Mail avec lien externe suspect | Mail reçu contenant un lien vers un domaine absent de la liste blanche, suivi d'un clic (logs du serveur mail, Elastic Agent). | Moyen |
| **4 — Accès initial et exécution (T1078, T1204, T1059)** | Acte 2 | Connexion anormale + processus suspect | Connexion d'un compte hors horaires (20h–7h) ou depuis une adresse inhabituelle (corrélation, à la place d'un UEBA) ; lancement de PowerShell encodé ou d'un script depuis un dossier temporaire. | Critique |
| **2b — Scan interne (T1046, T1087)** | Acte 2 | Balayage interne et énumération | Connexions d'un poste vers plus de 10 machines internes en moins d'une minute ; requêtes répétées vers l'annuaire. | Moyen |
| **5 — Mauvaise config et élévation (T1068)** | Acte 2 | Élévation de privilèges | Ajout d'un compte à un groupe administrateur, usage de sudo par un compte non habilité. | Critique |
| **6 — Persistance (T1137, T1114.003)** | Acte 3 | Règle de transfert de boîte mail | Création d'une règle de transfert automatique vers une adresse externe dans le webmail. | Critique |
| **7 — Évasion (T1562.001, T1562.002)** | Acte 3 | Arrêt de la journalisation | Elastic Agent arrêté ou silencieux (Fleet), service d'audit arrêté, journaux purgés. | Critique |
| **8 — Latéralisation (T1534, T1021)** | Acte 3 | Mail interne en masse / accès distant inhabituel | Volume anormal de mails internes depuis un même compte ; connexion SMB ou RDP inhabituelle vers le serveur de fichiers. | Moyen |
| **9 — Collecte et exfiltration (T1114, T1567)** | Acte 3 | Volume sortant anormal | Accès massif aux boîtes ou au partage, puis transfert sortant de plus de 50 Mo vers l'Internet simulé. | Critique |
| **10 — Sauvegardes (T1490)** | Acte 4 | Atteinte aux sauvegardes | Accès ou suppression de fichiers sur le serveur de sauvegarde hors plage de maintenance. | Critique |
| **11 — Impact (T1486, T1485, T1498, T1531)** | Acte 4 | Corrélation d'impact | Modifications massives de fichiers (FIM) + comptes désactivés ; DDoS et wiper simulés par logs injectés. | Critique |
| **12 — Reprise (RTO 10 min)** | Acte 4 | Vérification du retour à la normale | Fin des alertes et services joignables après restauration. | — |

> Note : pour l'évasion « couper la journalisation », la référence MITRE est T1562.001 (désactiver un outil de sécurité) et T1562.002 (journaux d'événements Windows). T1562.008 concerne les journaux cloud, absents de ce labo isolé.
