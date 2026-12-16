# Schéma réseau et matrice des flux — labo Nao Bank

> Issues #25 (schéma réseau) et #36 (architecture : VLAN, adressage, règles, matrice des flux). Labo **isolé** : aucune IP publique, aucune route vers le réseau du campus ni vers Internet pendant une partie.
> Base : `infra/Déploiement/infra/README.md`, `pfsense/regles.md`, cahier des charges v2 (§ 2). Les deux VLAN marqués **(proposé)** sont à valider par Alexandre.

## 1. Zones

| VLAN | Zone | Réseau | Passerelle (pfSense) | Machines | Joignable par les joueurs ? |
|---|---|---|---|---|---|
| 10 | PROD (postes employés) | 192.168.10.0/24 | .1 | PC-EMP-01, PC-EMP-02 | SOC B en bureau à distance |
| 20 | SRV (serveurs) | 192.168.20.0/24 | .1 | SRV-MAIL (.10), SRV-FICHIERS (.11), GHOSTS (.20) | Non |
| 30 | BACKUP | 192.168.30.0/24 | .1 | SRV-SAUVEGARDE (.10) | Non |
| 40 | SOC | 192.168.40.0/24 | .1 | SIEM-ELASTIC (.10) | SOC A et SOC B (Kibana) |
| 50 | DMZ **(proposé)** | 192.168.50.0/24 | .1 | DMZ-WEB (.10) : site public de Nao Bank | Red (scan externe, OSINT) |
| 60 | INTERNET-SIM **(proposé)** | 192.168.60.0/24 | .1 | INTERNET-SIM (.10) : page de capture du phishing, dépôt d'exfiltration | Red |
| 99 | ATTAQUANT | 192.168.99.0/24 | .1 | PC physiques des joueurs Red (Kali en clé USB ou VM locale) | Red |
| — | Régie | hors labo | — | CWR-BUS (MQTT, horloge), PC de régie, équipements de la salle | White team |

## 2. Schéma

```mermaid
flowchart LR
    subgraph SALLE ["Salle CWR"]
        WIFI1["Wi-Fi CWR<br/>équipe, régie, équipements"]
        WIFI2["Wi-Fi CWR-Player<br/>analystes SOC A et SOC B"]
        RED["PC du Red<br/>(filaire ou réseau CWR-Red, à trancher)"]
    end

    subgraph PVE ["Serveur Proxmox (labo isolé)"]
        FW{{"FW-PFSENSE<br/>trunk 802.1Q"}}
        V10["VLAN 10 PROD<br/>PC-EMP-01, 02"]
        V20["VLAN 20 SRV<br/>SRV-MAIL, SRV-FICHIERS, GHOSTS"]
        V30["VLAN 30 BACKUP<br/>SRV-SAUVEGARDE"]
        V40["VLAN 40 SOC<br/>SIEM-ELASTIC"]
        V50["VLAN 50 DMZ (proposé)<br/>DMZ-WEB"]
        V60["VLAN 60 INTERNET-SIM (proposé)"]
        V99["VLAN 99 ATTAQUANT"]
        BUS["CWR-BUS<br/>MQTT + horloge"]
    end

    RED --> V99
    WIFI2 -->|"Kibana 5601, RDP 3389"| V40
    WIFI1 --> BUS
    FW --- V10 & V20 & V30 & V40 & V50 & V60 & V99
```

## 3. Matrice des flux (ce qui est autorisé, tout le reste est bloqué et journalisé)

| N° | Source | Destination | Ports | Raison (étape du scénario) | Statut |
|---|---|---|---|---|---|
| 1 | PROD | SRV-MAIL | TCP 587, 993, 443 (webmail) | Messagerie des employés | Existant (+443 à ajouter) |
| 2 | PROD | SRV-FICHIERS | TCP 445 | Partages | Existant |
| 3 | PROD, SRV, BACKUP | SIEM-ELASTIC | TCP 8220, 9200 | Elastic Agent → Fleet / Elasticsearch | Existant |
| 4 | BACKUP | SRV-MAIL, SRV-FICHIERS | TCP 22 | Sauvegardes | Existant |
| 5 | ATTAQUANT | SRV-MAIL | TCP 25 | Envoi du mail piégé (étape 3) | Existant |
| 6 | ATTAQUANT | DMZ-WEB | TCP 80, 443 + scan | OSINT et scan externe (étapes 1, 2a) | À ajouter |
| 7 | PROD | INTERNET-SIM | TCP 80, 443 | Clic du ghost agent sur la page de capture (étape 3), exfiltration (étape 9) | À ajouter |
| 8 | ATTAQUANT | INTERNET-SIM | TCP 22, 80, 443 | Le Red administre son serveur et récupère les identifiants | À ajouter |
| 9 | PROD | SRV-FICHIERS | TCP 22 | **Faille volontaire** de l'étape 5 (règle trop large, voir `placement-failles.md`) | À ajouter, documentée |
| 10 | PROD | ATTAQUANT | TCP 4444 (ou port choisi par le Red) | Canal de commande simulé après l'accès initial (étape 4) | À ajouter, plafonné |
| 11 | Wi-Fi CWR-Player | SIEM-ELASTIC | TCP 5601 | Kibana pour SOC A et SOC B | À ajouter |
| 12 | Wi-Fi CWR-Player (SOC B) | PC-EMP-01, 02 | TCP 3389 | Bureau à distance pour la réponse | À ajouter |
| 13 | Toutes | Toutes | Tous | Défaut | Bloquer + journaliser |

**Interdits explicites** : ATTAQUANT → SOC (le Red ne doit jamais joindre Kibana), Wi-Fi CWR-Player → ATTAQUANT, tout VLAN → réseau du campus ou Internet.

## 4. Points à trancher (Alexandre, Yamao)

1. Adressage des VLAN 50 et 60 (proposition ci-dessus).
2. Séparation du Red sur le Wi-Fi : réseau CWR-Red, filaire ou règles par adresse (cahier des charges § 6).
3. Port du canal de commande simulé (ligne 10).
