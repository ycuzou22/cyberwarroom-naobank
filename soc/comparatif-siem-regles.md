# Étude Comparative SIEM & Règles de Détection SOC — Nao Bank

> **Formation uniquement** (60 min de jeu, horloge 60 → 40 → 20 → 0). En JPO, pas de SIEM en direct.

## 1. Étude comparative des solutions SIEM

| Critères | Wazuh | ELK Stack (Elasticsearch, Logstash, Kibana) | OpenSearch |
| :--- | :--- | :--- | :--- |
| **Facilité d'installation** | **Élevée** : script tout-en-un rapide à déployer sur Ubuntu Server. | **Moyenne** : nécessite de configurer et relier chaque brique séparément. | **Moyenne** : déploiement plus complexe pour un périmètre réduit. |
| **Détections natives** | **Très riches** : plus de 3 000 règles intégrées (MITRE ATT&CK, FIM, brute-force). | **Limitées** : demande de créer ou importer la majorité des règles manuellement. | **Limitées** : règles de sécurité à bâtir ou adapter en grande partie. |
| **Empreinte matérielle** | **Légère** : fonctionne avec 4 vCPU, 8 Go RAM et 50 Go de disque. | **Lourde** : forte consommation de RAM sur la JVM (16 Go+ recommandés). | **Lourde** : gourmand en mémoire et ressources disque. |
| **Documentation & Communauté** | Très claire, orientée SOC opérationnel et cas d'usage PME/ETI. | Très vaste mais orientée observabilité / recherche générique. | Bonne documentation technique mais moins orientée SOC débutant. |

**Décision retenue :** **Wazuh** est retenu pour sa rapidité de mise en œuvre, sa faible consommation matérielle sur l'infrastructure du lab et ses règles de détection prêtes à l'emploi.

---

## 2. Règles de détection SOC alignées sur le référentiel Blackout

| Étape Blackout & MITRE | Fenêtre (Formation) | Règle de détection | Description & condition de déclenchement | Criticité |
| :--- | :--- | :--- | :--- | :--- |
| **2 & 4 — Reconnaissance / Accès (T1595 / T1566)** | Phase 1 (0 → 12 min) | Tentatives de connexion inhabituelles & Phishing | Détection de tentatives de connexion inhabituelles vers des ports internes sensibles (hors flux légitimes connus) ou réception d'un courriel avec lien externe suspect / pièce jointe exécutable. | **Moyen** |
| **5 — Accès initial / Taupe (T1078)** | Phase 1 (UEBA, défi T1) | Connexion anormale UEBA (compte interne) | Alerte comportementale UEBA / corrélation horaire : connexion d'un collaborateur depuis une IP atypique, hors horaires habituels (20h–7h) ou accès hors périmètre. | **Critique** |
| **6 — Exécution (T1059)** | Phase 2 (12 → 30 min) | Processus suspect détecté par l'EDR | Lancement d'un interpréteur de commandes (PowerShell encodé, cmd, script) ou d'un binaire non signé depuis un répertoire temporaire utilisateur. | **Critique** |
| **7 — Persistence (T1098.003)** | Phase 2 (12 → 30 min) | Consentement OAuth suspect | Consentement accordé à une application tierce non référencée par un compte utilisateur, hors processus IT validé. | **Critique** |
| **7 — Persistence (T1114.003)** | Phase 2 (12 → 30 min) | Règle de transfert automatique de boîte mail | Création d'une règle de redirection ou de transfert automatique des messages d'une boîte mail interne vers une adresse externe. | **Critique** |
| **8 — Évasion des défenses (T1562.002)** | Phase 2 (12 → 30 min) | Modification ou arrêt de la journalisation | Désactivation de l'agent Wazuh/EDR, arrêt du service d'audit Windows/Syslog ou purge des journaux d'événements sécurité. | **Critique** |
| **9 — Découverte (T1087.002)** | Phase 3 (30 → 45 min) | Énumération massive de l'annuaire (AD / Entra ID) | Requêtes LDAP ou API Graph répétées visant à lister l'ensemble des utilisateurs, groupes privilégiés ou administrateurs du domaine. | **Moyen** |
| **10 — Mouvement latéral / Collecte (T1534)** | Phase 2 (12 → 30 min) | Envoi d'e-mails internes en masse | Diffusion soudaine d'un volume anormal de courriels internes depuis un même compte utilisateur (campagne de phishing interne ou propagation). | **Moyen** |
| **11 — Exfiltration (T1567)** | Phase 3 (30 → 45 min) | Alerte DLP / Exfiltration de données sensibles | Transfert sortant inhabituel de fichiers volumineux ou marqués confidentiels vers un service cloud externe ou une IP inconnue. | **Critique** |
| **12 — Impact (T1486 / T1490)** | Climax (45 → 60 min, RTO 10 min) | Corrélation d'Impact & Altération des sauvegardes | Modification, chiffrement massif de fichiers sur les partages critiques corrélé à une tentative d'accès ou de suppression des sauvegardes hors plage de maintenance. | **Critique** |
