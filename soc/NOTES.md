# Pôle SOC — notes de séance

## Séance du 12/11/2026

**Séverin** — tâches effectuées :
- Identification des différentes étapes de la kill chain à surveiller par le SOC.
- Identification des traces laissées par les attaques (phishing, scan réseau, connexions suspectes, accès aux sauvegardes).
- Identification des sources de logs : SIEM, réseau, messagerie et serveurs.
- Définition d'une mauvaise configuration initiale du SIEM : une règle de détection des connexions suspectes désactivée.
- Définition des moyens de détecter et de corriger cette mauvaise configuration.
- Livrable : `soc/detection-severin.md` (PR #9).

**Arsène** — tâches effectuées :
- Étude comparative des SIEM (Wazuh, ELK, OpenSearch).
- Rédaction des règles de détection et attribution des niveaux de criticité.
- Définition des besoins matériels de la VM SIEM pour le pôle Infra (4 vCPU, 8 Go RAM, 50 à 60 Go de disque).
- Livrable : `soc/comparatif-siem-regles.md` (PR #19).

## Décision SIEM

- **02/12/2026** : Wazuh proposé par le SOC (avec Alexandre et Adrian).
- **08/12/2026 — décision du lead, en vigueur** : **le SIEM est Elastic** (Kibana, Elastic Security). Une pile Elastic est déjà installée sur le serveur du campus (VM `SIEM-ELASTIC`, VLAN 40) et le serveur (≈ 27 Go de RAM utilisables) ne peut pas faire tourner deux SIEM. Les règles s'écrivent en règles Elastic Security (KQL ou EQL). Référence : `docs/cahier-des-charges-v2.md`.

## Numérotation de référence

Les deux livrables SOC suivent les **12 étapes du cahier des charges v2** (Formation 4 h) : 1 OSINT · 2a scan externe · 3 phishing · 4 accès initial et exécution · 2b scan interne · 5 mauvaise config et élévation · 6 persistance · 7 évasion · 8 latéralisation · 9 collecte et exfiltration · 10 sauvegardes · 11 impact · 12 reprise.
