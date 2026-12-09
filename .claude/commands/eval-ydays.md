---
description: Prépare l'évaluation YDays d'un membre (ou de tous) selon la grille, à valider par l'évaluateur.
argument-hint: "<slug-du-membre | tous>"
---

Arguments : `$ARGUMENTS`.

1. Si `tous` : lance en parallèle un agent `membre-<slug>` pour chaque membre dont `evaluer: true` dans `orchestration/equipe.yaml`.
   Sinon : lance seulement `membre-<slug>` (refuse si `evaluer: false`).
2. Consigne à chaque agent : « Prépare uniquement ton évaluation YDays sur toute la durée du projet, critère par critère selon `orchestration/grille-ydays.md`, avec une preuve par score. »
3. Écris le résultat dans `orchestration/rapports/eval-ydays-<AAAA-MM-JJ>.md` avec en tête :
   | Membre | C1 | C2 | C3 | C4 | C5 | C6 | C7 | Note proposée /20 |
4. Rappelle en fin de réponse : « Notes proposées — validation finale par l'évaluateur. »
