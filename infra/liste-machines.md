# Liste des machines du labo Nao Bank

> Remplace l'ancien lien Notion (un lien seul n'est pas un livrable, et il exposait des identifiants de page).
> Base : budget du cahier des charges v2 (§ 2.1) et `infra/Déploiement/infra/ansible/group_vars/vms.yml`. **À valider par Adrian** après mesure de la RAM réellement consommée par Elastic.

| Machine | Rôle | Type | VLAN | OS | vCPU | RAM (Go) | Disque (Go) | Snapshot avant session |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| FW-PFSENSE | Pare-feu et routage entre VLAN | VM | tous | pfSense | 2 | 1 | 10 | oui |
| PC-EMP-01 | Poste employé (cible du phishing) | VM | 10 PROD | Windows 11 | 2 | 4 | 40 | oui |
| PC-EMP-02 | Poste employé | VM | 10 PROD | Windows 11 | 2 | 4 | 40 | oui |
| SRV-MAIL | Messagerie + webmail Nao Bank | VM (LXC possible) | 20 SRV | Debian 13 | 1 | 1,5 | 15 | oui |
| SRV-FICHIERS | Partages de fichiers (cible du rançongiciel) | VM (LXC possible) | 20 SRV | Debian 13 | 1 | 1 | 20 | oui |
| SRV-SAUVEGARDE | Sauvegardes, restauration en 10 min | VM (LXC possible) | 30 BACKUP | Debian 13 | 1 | 1 | 40 | oui |
| SIEM-ELASTIC | SIEM des deux équipes SOC (Kibana, Elastic Security) — déjà installé | VM | 40 SOC | Ubuntu 22.04 | 4 | 8 (à relever) | 60 | oui |
| DMZ-WEB | Site public de Nao Bank + faux profils (OSINT, scan externe) | LXC | DMZ (à créer) | Debian | 1 | 0,5 | 10 | oui |
| INTERNET-SIM | « Internet » du labo : page de capture du phishing | LXC | à créer | Debian | 1 | 0,5 | 10 | oui |
| GHOSTS | Pilotage des ghost agents | LXC | 20 SRV | Debian | 1 | 2 | 20 | non |
| CWR-BUS | Bus MQTT + moteur de l'horloge | LXC | régie | Debian | 1 | 0,5 | 5 | non |
| **Total** | | | | | **17** | **24** | **270** | |

Hors serveur : les PC des joueurs Red (Kali en clé USB ou VM locale, VLAN 99) et les PC des analystes SOC (navigateur pour Kibana, client RDP).

Capacité de l'hôte (voir `inventaire-hyperviseur.md`) : ≈ 27 Go de RAM utilisables, 338 Go de thin pool. Restent ≈ 3 Go de RAM et ≈ 68 Go de disque pour les snapshots.
