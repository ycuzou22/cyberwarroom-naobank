# Missions — Alexandre Olivier

- **Rôle** : Référent Infra — architecture et segmentation réseau, plateforme et automatisation du déploiement, encadrement d'Adrian
- **Dernier rapport** : 2026-12-09 (point d'équipe, rapport `orchestration/rapports/2026-12-09.md`)
- **Taux d'avancement global** : 16 % (vérifié)

> Poids : importance relative (1 à 5). Avancement : 0-100 %.
> Statuts : à faire · en cours · en revue · terminé · bloqué
> Le lead fixe les missions ; l'élève ou l'agent met à jour l'avancement.

| ID | Mission | Poids | Avancement | Statut | Échéance | Issue / PR |
|----|---------|-------|------------|--------|----------|------------|
| M1 | S2 — Architecture : VLAN, adressage, règles pare-feu, matrice des flux (labo isolé, aucune IP publique) | 4 | 80 % | en cours | 2026-12-18 | #2 |
| M2 | S2 — Placement des failles : tableau machine / faille / étape de la kill chain (dont le port mal configuré de l'étape 5) | 3 | 0 % | à faire | 2026-12-18 | |
| M3 | S2 — Plateforme et déploiement automatisé (Ansible + pfSense), encadrement d'Adrian | 3 | 60 % | en cours | 2026-12-18 | #6 |
| M4 | S3 — Mapping phase → service CWR → signal pour le Blue (horloge, écrans, téléphone, FAX, chatbot) | 4 | 40 % | en cours | 2027-01-04 | #15 |
| M5 | S3 — Synchronisation narration / déclenchement : qui publie chaque message (white team ou automatique), garde-fou par phase | 2 | 30 % | en cours | 2027-01-04 | #15 |
| M6 | S3 — Mapping poussé dans infra/ et présenté à Adrian | 2 | 50 % | en cours | 2027-01-04 | #15 |
| M7 | S4 — Aligner l'infra sur Elastic avec le SOC : règles pfSense, accès Kibana pour SOC A et SOC B | 2 | 0 % | à faire | 2026-12-18 | |
| M8 | S4 — Ajouter la DMZ (site public de Nao Bank) et l'« Internet simulé » (page de capture du phishing) dans l'Ansible et le pfSense | 4 | 0 % | à faire | 2027-01-04 | PR infra/dmz-acte1 |
| M9 | S4 — Mapping des 4 actes de la Formation + mode JPO (horloge 3:00:00 et 10 min) | 3 | 0 % | à faire | 2027-01-04 | #15 |
| M10 | S4 — Réécrire vms.yml selon le budget du cahier des charges v2 (LXC, 2 postes Windows en clones liés, Kali hors du serveur, ≤ 27 Go) | 3 | 0 % | à faire | 2027-01-04 | |
| M11 | S4 — Wi-Fi : séparer le Red du SOC (réseau CWR-Red, filaire ou règles) et relier chaque réseau Wi-Fi à son VLAN | 3 | 0 % | à faire | 2026-12-18 | |
| M12 | S4 — Déployer le labo de l'acte 1 avec Adrian (6 janvier, 9 h 30–12 h 30) | 5 | 0 % | à faire | 2027-01-06 | |
| M13 | S4 — Surveiller le labo pendant le test de bout en bout de l'acte 1 (13 h 30–15 h 30) | 2 | 0 % | à faire | 2027-01-06 | |
| M14 | S4 — Moteur CWR avec Adrian : horloge 3:00:00, sauts de palier, services de la salle pilotés par MQTT | 3 | 0 % | à faire | AAAA-MM-JJ | |

## Historique
| Date | Taux global | Commentaire |
|------|-------------|-------------|
| 2026-12-02 | 19 % | Déploiement Ansible + règles pfSense fusionnés (#6) ; mapping des services ouvert (#15), changements demandés |
| 2026-12-09 | 19 % | Missions de la séance 4 ajoutées (cahier des charges v2) ; aucun commit depuis le 2 décembre |
| 2026-12-09 | 16 % | Point d'équipe (vérifié) : #15 non corrigée ; `vms.yml` à 31 Go pour 27 Go (3 Windows, Kali, pas de LXC ni MQTT) |
