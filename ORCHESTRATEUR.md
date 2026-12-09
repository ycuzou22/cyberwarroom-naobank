# Orchestrateur de projet — Claude Code

Un agent de suivi **par membre** + un agent **directeur de projet** qui vérifie le cap, pilotés par des commandes Claude Code.

## Installation (5 min)

1. Copie `.claude/`, `orchestration/`, `scripts/` et ce fichier à la racine du dépôt (ex. Cyber War Room).
2. Remplis `orchestration/equipe.yaml` : `github`, `emails` git et `role` de chaque membre.
   Astuce pour les emails : `git shortlog -sne --all`
3. Installe les dépendances et régénère les agents :
   `pip install pyyaml openpyxl python-docx python-pptx pypdf && python3 scripts/generer_agents.py`
   (les 4 dernières servent à lire Excel, Word, PowerPoint et PDF ; `pandoc` en option pour .odt/.ods)
4. Remplis `orchestration/PROJET.md` (vision, objectifs, jalons, hors-périmètre) — c'est la référence du directeur.
5. Remplis les missions dans `orchestration/equipe/<slug>.md` (ID, poids, échéance).
6. Optionnel mais conseillé : `gh auth login` pour que les agents lisent PR et issues.
7. Commit : `[ADD] orchestrateur de projet (agents + commandes)`

## Utilisation (dans `claude`, à la racine du dépôt)

| Commande | Effet |
|----------|-------|
| `/orchestre` | Point complet : tous les membres en parallèle → directeur → rapport `orchestration/rapports/<date>.md` |
| `/orchestre 2026-12-01` | Idem, sur une période choisie |
| `/suivi victor-serazin` | Point d'un seul membre |
| `/cap` | Le directeur seul : le projet est-il sur le cap ? |
| `/eval-ydays tous` | Préparation des évaluations YDays (notes proposées, à valider) |
| `/eval-ydays tony-kanku` | Évaluation d'un membre |

On peut aussi appeler un agent directement : « utilise l'agent membre-noe-ondo-ella pour l'aider sur sa mission M2 ».

## Architecture

```
/orchestre
 ├─ membre-victor-serazin ┐
 ├─ membre-adrian-jawosky │  en parallèle : commits/PR, avancement vérifié,
 ├─ …                     │  guidage, préparation YDays
 └─ membre-yamao-cuzou    ┘  (lead : suivi sans évaluation)
          ↓ rapports
 directeur-projet  → alignement avec PROJET.md, jalons, dérives, doublons, goulots
          ↓
 orchestration/rapports/<date>.md + mise à jour des fiches missions
```

## Taux d'avancement

Chaque fiche missions donne un poids (1-5) et un avancement (%) par mission.
Taux global = Σ(poids × avancement) / Σ(poids). L'agent **vérifie** le % déclaré contre les preuves git et propose un % corrigé si besoin.

## Livrables non-code

Les agents ouvrent les Excel, Word, PDF, PowerPoint et images commités, pas seulement le code :
- PDF / images → outil Read de Claude Code
- Excel / CSV / Word / PowerPoint / OpenDocument → `python3 scripts/lire_livrable.py <fichier>` (texte, tableaux, formules, % de cellules vides)

Chaque agent membre vérifie complétude, cohérence avec la mission, qualité et absence de secrets ; le directeur vérifie que les documents de pilotage (planning, cahier des charges…) collent à `PROJET.md`.
Test manuel : `python3 scripts/lire_livrable.py docs/planning.xlsx`

## Réutiliser pour un autre projet

Copie les mêmes dossiers dans l'autre dépôt, modifie `projet:` et `membres:` dans `equipe.yaml`, relance le script, réécris `PROJET.md`. Les agents se nomment `membre-<slug>` partout, donc les commandes restent identiques.

## Garde-fous

- Les agents sont en **lecture seule** sur le code (outils Read, Grep, Glob, Bash) ; seul `/orchestre` met à jour les fiches et rapports.
- Pas de preuve dans le dépôt → « non observé », jamais une supposition.
- Les notes YDays sont des **propositions** ; la validation reste celle de l'évaluateur.
- `PROJET.md` n'est modifié que par le lead.
