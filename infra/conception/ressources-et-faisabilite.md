# Ressources de l'hyperviseur et faisabilité pour la séance 4

> Issues #26 (besoins totaux face à la capacité) et #29 (manques signalés à Alexandre). Chiffres : `infra/liste-machines.md` et cahier des charges v2 (§ 2.1).

## 1. Besoins totaux face à la capacité

| Ressource | Capacité utilisable | Besoin (11 machines) | Marge | Verdict |
|---|---|---|---|---|
| vCPU | 16 threads | 18 vCPU attribués | Surallocation 1,1× | OK : les VM ne sont pas toutes chargées en même temps |
| RAM | ≈ 27 Go (32 Go − Proxmox) | 24 Go | ≈ 3 Go | **Juste** : aucune VM de plus possible |
| Disque | 338 Go (thin pool) | 270 Go | ≈ 68 Go pour les snapshots | OK si les postes Windows sont des clones liés |
| Réseau | 1 carte | Pics : RDP du SOC B, exfiltration plafonnée à 200 Mo | — | À mesurer (`ethtool`, `iperf3`) |

## 2. Manques pour la séance 4 (test de l'acte 1, 6 janvier)

| # | Manque | Bloque | Responsable | Priorité |
|---|---|---|---|---|
| 1 | VLAN DMZ et INTERNET-SIM non créés (adressage proposé dans `schema-reseau.md`) | Étapes 1, 2a, 3 | Alexandre | Haute |
| 2 | Conteneurs DMZ-WEB, INTERNET-SIM, GHOSTS, CWR-BUS absents de `vms.yml` | Acte 1 entier | Alexandre, Adrian | Haute |
| 3 | Modèles `tpl-win11` et `tpl-pfsense` à préparer à la main | Postes employés, pare-feu | Adrian | Haute |
| 4 | Jeton d'enrôlement Fleet à créer dans Kibana | Remontée des logs des postes | Alexandre | Haute |
| 5 | RAM réellement consommée par Elastic non mesurée | Marge de RAM | Adrian | Moyenne |
| 6 | Temps de rollback des snapshots inconnu (objectif ≤ 15 min) | Enchaînement des parties | Adrian | Moyenne |
| 7 | Séparation du Red sur le Wi-Fi non tranchée | Sécurité du SIEM | Yamao | Haute |
| 8 | Ghost agent « clic phishing » non prototypé | Étape 3 | Tony | Haute |

**Conclusion** : l'acte 1 est faisable le 6 janvier si les manques 1 à 4, 7 et 8 sont réglés avant le 4 janvier. Les manques 5 et 6 se mesurent pendant la séance.
