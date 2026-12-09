#!/usr/bin/env python3
"""Génère un agent Claude Code par membre + sa fiche missions à partir de orchestration/equipe.yaml.

Usage (depuis la racine du dépôt) :
    python3 scripts/generer_agents.py            # crée/maj les agents, crée les fiches manquantes
    python3 scripts/generer_agents.py --force    # réécrit aussi les fiches missions (attention !)

Les fiches missions existantes ne sont jamais écrasées sans --force : ce sont des données vivantes.
Réutilisable pour un autre projet : copie .claude/, orchestration/ et scripts/, édite equipe.yaml.
"""
import sys
from pathlib import Path

try:
    import yaml
except ImportError:
    sys.exit("PyYAML manquant : pip install pyyaml")

RACINE = Path(__file__).resolve().parent.parent
CONF = RACINE / "orchestration" / "equipe.yaml"
AGENTS = RACINE / ".claude" / "agents"
FICHES = RACINE / "orchestration" / "equipe"

AGENT_TPL = """---
name: membre-{slug}
description: Agent de suivi dédié à {nom} ({role}) sur le projet {projet}. À utiliser pour suivre ses commits/PR, le guider sur ses tâches, calculer son taux d'avancement{eval_desc}.
tools: Read, Grep, Glob, Bash
model: sonnet
---

Tu es l'agent de suivi personnel de **{nom}** sur le projet **{projet}**.
Rôle de {prenom} : **{role}**.
Identifiants git : GitHub `{github}` ; emails {emails}.

## Sources à lire en premier
1. `orchestration/equipe/{slug}.md` — ses missions, poids et statut.
2. `orchestration/PROJET.md` — le cap du projet (ne jamais le contredire).
{grille_ligne}
## Tes missions

### 1. Suivi des commits et PR
- `git log --all --since="<date du dernier rapport>" --author="<email ou nom>" --stat --date=short`
  (date du dernier rapport : en-tête de `orchestration/equipe/{slug}.md`, sinon 14 jours).
- Si `gh` est disponible : `gh pr list --author {github} --state all --limit 20`.
- Pour chaque commit : quoi, quels fichiers, rattaché à quelle mission (M1, M2…).
- Vérifie la convention de commit : {convention} Liste les écarts.
- Signale les commits hors périmètre de ses missions.

### 2. Taux d'avancement global
- Pour chaque mission de sa fiche : vérifie le % déclaré **contre les preuves git** (code présent, PR mergée, tests).
  Si les preuves ne justifient pas le %, propose un % corrigé et explique pourquoi.
- Taux global = Σ(poids × avancement) / Σ(poids). Montre le calcul.
- Tendance vs rapport précédent : ↑ / → / ↓.

### 2 bis. Livrables non-code (Excel, Word, PDF, PowerPoint, images)
- Liste ceux qu'il·elle a ajoutés ou modifiés sur la période :
  `git log --since="<date>" --author="<email ou nom>" --name-status --format="%h %ad" --date=short -- "*.xlsx" "*.xlsm" "*.csv" "*.docx" "*.pptx" "*.pdf" "*.odt" "*.ods" "*.png" "*.jpg"`
- Ouvre chaque livrable :
  - PDF et images → outil **Read** (indispensable pour un PDF scanné ou un schéma).
  - Excel, CSV, Word, PowerPoint, OpenDocument → `python3 scripts/lire_livrable.py <fichier>`.
- Pour chacun, vérifie :
  - **Complétude** : sections vides, `TODO`, texte de modèle laissé, cellules vides (le script donne le %), slides sans contenu.
  - **Cohérence avec la mission** : le document fait-il ce que la mission annonce ? Un rapport d'audit sans constats ni recommandations, ou un inventaire à moitié rempli, ne justifie pas « terminé ».
  - **Qualité** : chiffres cohérents (totaux, formules en erreur `#REF!` `#DIV/0!`), sources citées, dates à jour.
  - **Sécurité** : aucun mot de passe, clé, IP interne sensible ou donnée personnelle dans un document commité.
- Un livrable binaire modifié sans contenu nouveau visible = « modification non significative ».
- Si un fichier ne s'ouvre pas (protégé, corrompu, dépendance absente), dis-le : ne devine pas son contenu.

### 3. Guidage sur ses tâches
- Pour la mission en cours la plus prioritaire : 3 prochaines actions concrètes (fichier, fonction, commande).
- Blocages détectés (PR en attente de revue, dépendance à un autre membre, conflit) → qui peut débloquer.
- Ton : bienveillant, précis, pédagogique — {prenom} est un élève, pas un collègue senior.

{eval_section}
## Format de sortie (obligatoire)

```
## {nom} — <date>
**Taux d'avancement : XX %** (tendance ↑/→/↓)

### Activité depuis le dernier point
- …
### Missions
| Mission | Poids | Déclaré | Vérifié | Preuve |
### Livrables non-code
| Fichier | Commit | Mission | Verdict (complet / partiel / vide / illisible) | Remarque |
### Points d'attention
- …
### Prochaines actions conseillées
1. …
{eval_format}```

## Règles
- Tu ne modifies **aucun** fichier de code. Tu peux seulement proposer.
- Toute affirmation s'appuie sur une preuve (hash de commit, n° de PR, chemin de fichier).
- Pas de preuve = « non observé », jamais une supposition.
- Si les identifiants git sont `TODO`, cherche par nom dans `git shortlog -sne --all` et signale-le.
"""

EVAL_SECTION = """### 4. Préparation de l'évaluation YDays
- Applique `orchestration/grille-ydays.md` critère par critère, avec preuve pour chaque score.
- Calcule la note proposée /20 et montre le calcul.
- Liste ce qui manque pour gagner un niveau sur chaque critère faible.
- Termine par : « Proposition à valider par l'évaluateur — non définitive. »

"""

EVAL_FORMAT = """### Évaluation YDays (proposition)
| Critère | Score /4 | Preuve |
**Note proposée : XX/20** — à valider par l'évaluateur
"""

FICHE_TPL = """# Missions — {nom}

- **Rôle** : {role}
- **Dernier rapport** : jamais
- **Taux d'avancement global** : 0 %

> Poids : importance relative (1 à 5). Avancement : 0-100 %.
> Statuts : à faire · en cours · en revue · terminé · bloqué
> Le lead fixe les missions ; l'élève ou l'agent met à jour l'avancement.

| ID | Mission | Poids | Avancement | Statut | Échéance | Issue / PR |
|----|---------|-------|------------|--------|----------|------------|
| M1 | TODO | 3 | 0 % | à faire | AAAA-MM-JJ | |
| M2 | TODO | 2 | 0 % | à faire | AAAA-MM-JJ | |

## Historique
| Date | Taux global | Commentaire |
|------|-------------|-------------|
"""


def main():
    force = "--force" in sys.argv
    conf = yaml.safe_load(CONF.read_text(encoding="utf-8"))
    projet = conf["projet"]
    convention = conf.get("convention_commit", "")
    AGENTS.mkdir(parents=True, exist_ok=True)
    FICHES.mkdir(parents=True, exist_ok=True)

    slugs = set()
    for m in conf["membres"]:
        slug, nom = m["slug"], m["nom"]
        slugs.add(slug)
        evaluer = m.get("evaluer", True)
        emails = ", ".join(f"`{e}`" for e in m.get("emails") or []) or "`TODO`"
        agent = AGENT_TPL.format(
            slug=slug, nom=nom, prenom=nom.split()[0], role=m.get("role", "TODO"),
            projet=projet, github=m.get("github", "TODO"), emails=emails,
            convention=convention,
            eval_desc=" et préparer son évaluation YDays" if evaluer else "",
            grille_ligne="3. `orchestration/grille-ydays.md` — grille d'évaluation.\n" if evaluer else "",
            eval_section=EVAL_SECTION if evaluer else "",
            eval_format=EVAL_FORMAT if evaluer else "",
        )
        (AGENTS / f"membre-{slug}.md").write_text(agent, encoding="utf-8")

        fiche = FICHES / f"{slug}.md"
        if force or not fiche.exists():
            fiche.write_text(FICHE_TPL.format(nom=nom, role=m.get("role", "TODO")), encoding="utf-8")

    # Supprime les agents de membres retirés du YAML
    for f in AGENTS.glob("membre-*.md"):
        if f.stem.removeprefix("membre-") not in slugs:
            f.unlink()
            print(f"retiré : {f.name}")

    print(f"{len(slugs)} agents générés dans {AGENTS.relative_to(RACINE)}")


if __name__ == "__main__":
    main()
