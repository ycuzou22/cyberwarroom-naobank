# Étude Comparative SIEM & Règles de Détection SOC — Nao Bank

## 1. Étude comparative des solutions SIEM

| Critères | Wazuh | ELK Stack (Elasticsearch, Logstash, Kibana) | OpenSearch |
| :--- | :--- | :--- | :--- |
| **Facilité d'installation** | **Élevée** : script tout-en-un rapide à déployer sur Ubuntu Server. | **Moyenne** : nécessite de configurer et relier chaque brique séparément. | **Moyenne** : déploiement plus complexe pour un périmètre réduit. |
| **Détections natives** | **Très riches** : plus de 3 000 règles intégrées (MITRE ATT&CK, FIM, brute-force). | **Limitées** : demande de créer ou importer la majorité des règles manuellement. | **Limitées** : règles de sécurité à bâtir ou adapter en grande partie. |
| **Empreinte matérielle** | **Légère** : fonctionne avec 4 vCPU, 8 Go RAM et 50 Go de disque. | **Lourde** : forte consommation de RAM sur la JVM (16 Go+ recommandés). | **Lourde** : gourmand en mémoire et ressources disque. |
| **Documentation & Communauté** | Très claire, orientée SOC opérationnel et cas d'usage PME/ETI. | Très vaste mais orientée observabilité / recherche générique. | Bonne documentation technique mais moins orientée SOC débutant. |

**Décision retenue :** **Wazuh** est retenu pour sa rapidité de mise en œuvre, sa faible consommation matérielle sur l'infrastructure du lab et ses règles de détection prêtes à l'emploi.

---

## 2. Règles de détection SOC par étape de la Kill Chain

| Étape Kill Chain | Règle de détection | Description & condition de déclenchement | Criticité |
| :--- | :--- | :--- | :--- |
| **1. Reconnaissance** | Scan réseau / découverte d'hôtes | Détection d'un balayage ICMP/ARP ou de requêtes répétées vers plusieurs IP internes depuis une même source. | **Faible** |
| **1. Reconnaissance** | Énumération des ports ouverts | Détection de multiples tentatives de connexion TCP/UDP sur des ports distincts (type Nmap) en moins de 60 secondes. | **Moyen** |
| **2. Accès initial** | Tentative de phishing / pièce jointe suspecte | Réception d'un courriel avec lien externe non réputé, usurpation de domaine ou pièce jointe exécutable/macro. | **Moyen** |
| **3. Compromission** | Compromission d'une boîte mail (Mailbox) | Création suspecte d'une règle de transfert automatique externe ou accès à la messagerie depuis une IP inhabituelle. | **Critique** |
| **3. Compromission** | Compromission d'un compte Microsoft 365 | Connexion réussie après plusieurs échecs (brute-force), depuis un pays atypique ou changement inattendu de méthode MFA. | **Critique** |
| **4. Impact / Exfiltration** | Accès et modification des sauvegardes | Authentification sur le serveur/stockage de sauvegarde hors plage de maintenance, suppression ou chiffrement de snapshots. | **Critique** |Q
