# Missions — Séverin Bankole

- **Rôle** : Référent SOC (Blue) — détection, mauvaise configuration du SIEM, arbre de décision Blue, relecture d'Arsène
- **Dernier rapport** : 2026-12-09 (point d'équipe, rapport `orchestration/rapports/2026-12-09.md`)
- **Taux d'avancement global** : 18 % (vérifié)

> Poids : importance relative (1 à 5). Avancement : 0-100 %.
> Statuts : à faire · en cours · en revue · terminé · bloqué
> Le lead fixe les missions ; l'élève ou l'agent met à jour l'avancement.

| ID | Mission | Poids | Avancement | Statut | Échéance | Issue / PR |
|----|---------|-------|------------|--------|----------|------------|
| M1 | S2 — Tableau « ce que le SOC doit voir » sur les 12 étapes (étape → trace → emplacement) | 4 | 100 % | en revue | 2026-12-18 | #9 |
| M2 | S2 — Mauvaise configuration du SIEM : faille initiale, repérage, correction | 3 | 100 % | en revue | 2026-12-18 | #9 |
| M3 | S2 — Relecture d'Arsène : chaque règle reliée à une étape (reste à passer sur la nouvelle numérotation) | 2 | 70 % | en cours | 2026-12-18 | #9 |
| M4 | S3 — Arbre Blue : décisions SOC par phase, branches réussite / échec, effet sur l'horloge | 4 | 0 % | à faire | 2027-01-04 |  |
| M5 | S3 — Points de non-retour par palier et comment les éviter | 3 | 0 % | à faire | 2027-01-04 |  |
| M6 | S3 — Relecture d'Arsène sur l'arbre Blue (chaque branche → action concrète) | 1 | 0 % | à faire | 2027-01-04 |  |
| M7 | S4 — Résoudre avec Arsène le conflit sur soc/NOTES.md, taguer les commits de #9 | 1 | 0 % | à faire | 2026-12-18 | #9 |
| M8 | S4 — Adapter la détection et la mauvaise config à Elastic (décision du 8 décembre) | 2 | 0 % | à faire | 2026-12-18 | #9 |
| M9 | S4 — Détections des 12 étapes avec leur fenêtre par acte de la Formation 4 h | 3 | 20 % | en cours | 2027-01-04 | #9 |
| M10 | S4 — 6 janvier matin : installer les règles des étapes 1 à 4 dans le SIEM et écrire les fiches de réponse SOC A / SOC B de l'acte 1 (avec Arsène) | 4 | 0 % | à faire | 2027-01-06 |  |
| M11 | S4 — 6 janvier après-midi : jouer le SOC A pendant le test de bout en bout de l'acte 1 | 2 | 0 % | à faire | 2027-01-06 |  |

## Historique
| Date | Taux global | Commentaire |
|------|-------------|-------------|
| 2026-12-02 | — | Détection sur 12 étapes et mauvaise config validées en review (#9) ; relecture d'Arsène et forme à reprendre |
| 2026-12-09 | 31 % | Fiche créée : missions des séances 2, 3 et 4 (cahier des charges v2) ; avancement estimé par le lead d'après le dépôt |
| 2026-12-09 | 18 % | Point d'équipe (vérifié) : `detection-severin.md` sur Wazuh/M365 et ancienne numérotation, non fusionné (#9) ; M8 Elastic pas commencée |
