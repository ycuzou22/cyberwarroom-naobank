# Missions — Arsène Hodonou

- **Rôle** : SOC (Blue) — comparatif SIEM, règles de détection, besoins SOC pour l'Infra ; renfort Infra au déploiement
- **Dernier rapport** : 2026-12-09 (point d'équipe, rapport `orchestration/rapports/2026-12-09.md`)
- **Taux d'avancement global** : 23 % (vérifié)

> Poids : importance relative (1 à 5). Avancement : 0-100 %.
> Statuts : à faire · en cours · en revue · terminé · bloqué
> Le lead fixe les missions ; l'élève ou l'agent met à jour l'avancement.

| ID | Mission | Poids | Avancement | Statut | Échéance | Issue / PR |
|----|---------|-------|------------|--------|----------|------------|
| M1 | S2 — Comparatif Wazuh / ELK / OpenSearch + proposition (validé en review ; la décision a depuis basculé sur Elastic, déjà installé) | 3 | 100 % | en revue | 2026-12-18 | #19 |
| M2 | S2 — Règles de détection : une par étape détectable, numérotées 1 à 12 avec les IDs ATT&CK du référentiel, fenêtre par phase (reste : étapes 1 à 4, IDs des étapes 7, 8 et 12, forme de la PR) | 5 | 70 % | en cours | 2026-12-18 | #19 |
| M3 | S2 — Besoins SOC pour l'Infra (vCPU, RAM, disque de la VM SIEM) | 2 | 100 % | en revue | 2026-12-18 | #19 |
| M4 | S3 — Branches détaillées de l'arbre Blue : action + conséquence chiffrée sur l'horloge | 3 | 0 % | à faire | 2027-01-04 |  |
| M5 | S3 — Association détection ↔ rebondissement (une alerte par rebondissement de Noé, rebondissements invisibles notés) | 2 | 0 % | à faire | 2027-01-04 |  |
| M6 | S3 — Arbre Blue intégré à la trame | 2 | 0 % | à faire | 2027-01-04 |  |
| M7 | S4 — Traduire les règles en Elastic Security et corriger soc/NOTES.md (la décision « SIEM-WAZUH » n'est plus d'actualité) | 3 | 0 % | à faire | 2026-12-18 | #19 |
| M8 | S4 — Résoudre avec Séverin le conflit sur soc/NOTES.md entre #9 et #19 | 1 | 0 % | à faire | 2026-12-18 | #19 |
| M9 | S4 — Règles des étapes 1 à 4 dans Elastic Security, testées sur des logs rejoués | 4 | 0 % | à faire | 2027-01-04 | #19 |
| M10 | S4 — 6 janvier matin : installer les règles des étapes 1 à 4 dans le SIEM et écrire les fiches de réponse SOC A / SOC B de l'acte 1 (avec Séverin) | 4 | 0 % | à faire | 2027-01-06 |  |
| M11 | S4 — 6 janvier après-midi : jouer le SOC B pendant le test de bout en bout de l'acte 1 | 2 | 0 % | à faire | 2027-01-06 |  |

## Historique
| Date | Taux global | Commentaire |
|------|-------------|-------------|
| 2026-11-12 | — | Premier comparatif SIEM (Word) |
| 2026-12-02 | — | Comparatif + règles des étapes 5 à 12 alignés sur Blackout, colonne Fenêtre ajoutée (#19), changements demandés |
| 2026-12-09 | 27 % | Fiche créée : missions des séances 2, 3 et 4 (cahier des charges v2) ; avancement estimé par le lead d'après le dépôt |
| 2026-12-09 | 23 % | Point d'équipe (vérifié) : comparatif conclut Wazuh et `soc/NOTES.md` acte SIEM-WAZUH, contraire au cap ; règles sans étapes 1 et 3, horloge 60 min |
