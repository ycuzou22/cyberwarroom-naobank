# Missions — Adrian Jawosky

- **Rôle** : Infra — machines virtuelles, ressources de l'hyperviseur, déploiement du labo (encadré par Alexandre)
- **Dernier rapport** : 2026-12-09 (point d'équipe, rapport `orchestration/rapports/2026-12-09.md`)
- **Taux d'avancement global** : 6 % (vérifié)

> Poids : importance relative (1 à 5). Avancement : 0-100 %.
> Statuts : à faire · en cours · en revue · terminé · bloqué
> Le lead fixe les missions ; l'élève ou l'agent met à jour l'avancement.

| ID | Mission | Poids | Avancement | Statut | Échéance | Issue / PR |
|----|---------|-------|------------|--------|----------|------------|
| M1 | S2 — Liste des machines (nom, rôle, OS, ressources) dans le dépôt, selon le budget du cahier des charges v2 (Elastic, DMZ, Internet simulé, LXC, 2 postes Windows) | 4 | 20 % | en cours | 2026-12-18 | #13 |
| M2 | S2 — Schéma réseau : zones, connexions, ports ouverts, cohérent avec le plan VLAN d'Alexandre et le Wi-Fi CWR / CWR-Player | 3 | 0 % | à faire | 2026-12-18 | |
| M3 | S2 — Ressources de l'hyperviseur : besoins totaux vs capacité, manques signalés à Alexandre | 4 | 50 % | en cours | 2026-12-18 | #13 |
| M4 | S3 — Fiche technique des déclencheurs : entrée/sortie par service CWR + continuité des ghost agents | 3 | 0 % | à faire | 2027-01-04 | |
| M5 | S3 — Arbre technique des effets : état technique → effet en salle, cohérent avec le mapping d'Alexandre (#15) | 2 | 0 % | à faire | 2027-01-04 | |
| M6 | S3 — Faisabilité pour la séance 4 : manques signalés à Alexandre | 3 | 20 % | en cours | 2026-12-18 | #13 |
| M7 | S4 — Mesurer le temps de rollback des snapshots et le débit réseau (ethtool, iperf3) | 3 | 0 % | à faire | 2026-12-18 | #13 |
| M8 | S4 — Retirer le nom d'hôte réel et l'identifiant utilisateur du document d'inventaire, passer les fichiers en .md, taguer les commits | 1 | 0 % | à faire | 2026-12-18 | #13 |
| M9 | S4 — Déployer le labo de l'acte 1 avec Alexandre (pare-feu, DMZ, serveur mail, 1 poste employé, SIEM, Internet simulé, snapshot « état initial ») | 5 | 0 % | à faire | 2027-01-06 | |
| M10 | S4 — Surveiller le labo pendant le test de bout en bout de l'acte 1 (13 h 30–15 h 30) | 2 | 0 % | à faire | 2027-01-06 | |
| M11 | S4 — Moteur CWR avec Alexandre : horloge 3:00:00, sauts de palier, services de la salle pilotés par MQTT | 3 | 0 % | à faire | AAAA-MM-JJ | |

## Historique
| Date | Taux global | Commentaire |
|------|-------------|-------------|
| 2026-12-02 | 10 % | Inventaire matériel du serveur poussé (#13) : capacité relevée, besoins non chiffrés, liste des machines restée sur Notion |
| 2026-12-09 | 10 % | Missions de la séance 4 ajoutées (cahier des charges v2) ; aucun commit depuis le 2 décembre |
| 2026-12-09 | 6 % | Point d'équipe (vérifié) : M1 5 % (lien Notion seul), M3 40 % (besoins non chiffrés), M6 10 % ; #13 sans reprise, nom d'hôte réel encore publié |
