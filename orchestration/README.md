# 🎷 Orchestrateur de projet — Cyber War Room

Orchestrateur basé sur **Claude Code** pour piloter le projet Cyber War Room (Nao Bank) :
un **agent de suivi par membre** de l'équipe et un **agent directeur de projet** qui vérifie que le projet garde son cap.

> Environnement de référence : **Ubuntu 24.04 LTS** (natif ou WSL 2 sous Windows).

---

## Sommaire

1. [À quoi ça sert](#1-à-quoi-ça-sert)
2. [Fonctionnement](#2-fonctionnement)
3. [Prérequis](#3-prérequis)
4. [Installation](#4-installation)
5. [Configuration](#5-configuration)
6. [Lancement et commandes](#6-lancement-et-commandes)
7. [Rapports produits](#7-rapports-produits)
8. [Arborescence](#8-arborescence)
9. [Dépannage](#9-dépannage)
10. [Réutiliser sur un autre projet](#10-réutiliser-sur-un-autre-projet)
11. [Règles et garde-fous](#11-règles-et-garde-fous)

---

## 1. À quoi ça sert

| Besoin | Réponse de l'orchestrateur |
|--------|----------------------------|
| Savoir ce que chaque membre a fait | Analyse de ses commits et PR depuis le dernier point |
| Connaître l'avancement réel | Taux d'avancement pondéré par mission, **vérifié contre les preuves git** |
| Aider un membre bloqué | 3 prochaines actions concrètes et identification des blocages |
| Préparer les évaluations YDays | Note proposée /20, critère par critère, avec preuves |
| Vérifier la direction du projet | Contrôle des dérives, jalons, doublons et goulots par rapport à `PROJET.md` |
| Contrôler les livrables non-code | Lecture des Excel, Word, PDF, PowerPoint et images commités |

---

## 2. Fonctionnement

```
                         /orchestre
                             │
      ┌──────────────┬───────┴───────┬──────────────┐
      ▼              ▼               ▼              ▼
 membre-victor  membre-adrian  …  membre-tony   membre-yamao     ← en parallèle
      │              │               │              │
      └──────────────┴───────┬───────┴──────────────┘
                             │ rapports individuels
                             ▼
                     directeur-projet                            ← vérifie le cap
                             │
                             ▼
          orchestration/rapports/AAAA-MM-JJ.md
          + mise à jour des fiches orchestration/equipe/<slug>.md
```

### Les agents membres (`.claude/agents/membre-<slug>.md`)

Un agent par personne, généré à partir de `orchestration/equipe.yaml`. Chaque agent :

1. **Suit les commits et PR** du membre (`git log --author`, `gh pr list`) et vérifie la convention de commit `[TAG] description`.
2. **Calcule le taux d'avancement** à partir de sa fiche missions :
   `Taux = Σ(poids × avancement) / Σ(poids)`, avec le % déclaré corrigé s'il n'est pas justifié par le dépôt.
3. **Contrôle les livrables non-code** (complétude, cohérence avec la mission, erreurs, données sensibles).
4. **Guide le membre** : prochaines actions et blocages à lever.
5. **Prépare l'évaluation YDays** selon `orchestration/grille-ydays.md` (sauf pour le lead).

### L'agent directeur (`.claude/agents/directeur-projet.md`)

Il ne suit personne en particulier : il suit **la direction du projet**. Il compare l'état réel du dépôt à `orchestration/PROJET.md` et vérifie :

- l'alignement de chaque chantier avec un objectif ;
- le travail hors périmètre ou contraire aux choix techniques figés ;
- l'état des jalons (dans les temps / à risque / en retard) ;
- les trous, doublons, goulots et la répartition de la charge ;
- la cohérence des documents de pilotage (planning, cahier des charges…) ;
- la sécurité de base (secrets commités, etc.).

Il termine par une liste de **décisions à prendre par le lead**.

---

## 3. Prérequis

### Système

| Élément | Version / remarque |
|---------|--------------------|
| OS | Ubuntu 24.04 LTS (natif ou WSL 2) |
| RAM | 4 Go minimum |
| Dépôt | Cloné dans le système de fichiers Linux (`~/…`), **pas** dans `/mnt/c/…` sous WSL (lenteur) |

### Logiciels

| Outil | Rôle | Installation |
|-------|------|--------------|
| `git` | Historique des commits | `apt` |
| `gh` (GitHub CLI) | Lecture des PR et issues | `apt` |
| `python3` + `python3-venv` | Scripts de génération et de lecture des livrables | `apt` |
| `pandoc` *(optionnel)* | Lecture des `.odt`, `.ods`, `.odp` | `apt` |
| Claude Code | Exécution des agents | installateur officiel |

### Bibliothèques Python

`pyyaml`, `openpyxl`, `python-docx`, `python-pptx`, `pypdf` — installées dans un environnement virtuel dédié.

> ⚠️ Ubuntu 24.04 refuse `pip install` hors environnement virtuel (`externally-managed-environment`) : c'est pour ça qu'on utilise un venv.

### Comptes

- Un compte **Claude Pro, Max, Team, Enterprise** ou **Console (API)** — le plan gratuit ne donne pas accès à Claude Code.
- Un compte **GitHub** ayant accès au dépôt.

---

## 4. Installation

Toutes les commandes se lancent dans un terminal Ubuntu (ou WSL Ubuntu-24.04), à la racine du dépôt.

### 4.1 Paquets système

```bash
sudo apt update
sudo apt install -y git gh curl python3-venv python3-pip pandoc
```

### 4.2 Claude Code

```bash
curl -fsSL https://claude.ai/install.sh | bash
```

Ouvre un **nouveau terminal**, puis vérifie :

```bash
claude --version
```

Si `claude: command not found` :

```bash
echo 'export PATH="$HOME/.local/bin:$PATH"' >> ~/.bashrc
source ~/.bashrc
```

### 4.3 Environnement Python de l'orchestrateur

À faire une seule fois. Il est créé hors du dépôt pour ne jamais être commité.

```bash
python3 -m venv ~/.venvs/orchestrateur
source ~/.venvs/orchestrateur/bin/activate
pip install pyyaml openpyxl python-docx python-pptx pypdf
```

Vérification :

```bash
python3 -c "import yaml, openpyxl, docx, pptx, pypdf; print('ok')"
```

### 4.4 Connexion GitHub

```bash
gh auth login        # GitHub.com → HTTPS → navigateur
gh auth setup-git    # git push utilise la session gh
```

> Sous WSL, si le navigateur ne s'ouvre pas, copie le lien affiché dans ton navigateur Windows.

### 4.5 Raccourci de lancement (conseillé)

L'environnement Python doit être actif **avant** de lancer `claude`, sinon les agents ne peuvent pas lire les fichiers Excel/Word/PowerPoint. L'alias `cwr` s'en charge :

```bash
cd ~/chemin/vers/cyberwarroom-naobank
echo "alias cwr='cd $(pwd) && source ~/.venvs/orchestrateur/bin/activate && claude'" >> ~/.bashrc
source ~/.bashrc
```

---

## 5. Configuration

### 5.1 L'équipe — `orchestration/equipe.yaml`

Source unique de vérité pour générer les agents.

```yaml
  - nom: Alexandre Olivier
    slug: alexandre-olivier          # identifiant technique, sans accent ni espace
    github: Alexous-O                 # identifiant GitHub (celui qui ouvre les PR)
    emails: [93724205+Alexous-O@users.noreply.github.com]   # TOUS les e-mails de commit
    role: Infra — déploiement Docker et réseau du lab
    evaluer: true                     # false = suivi sans évaluation YDays (lead)
```

Pour retrouver les e-mails de commit de chacun :

```bash
git fetch --all
git shortlog -sne --all
```

Pour retrouver l'identifiant GitHub correspondant à un e-mail :

```bash
gh api "search/commits?q=author-email:<email>" --jq '.items[0].author.login'
```

> Un e-mail `<numéro>+<login>@users.noreply.github.com` contient directement l'identifiant GitHub (`<login>`).

### 5.2 Générer les agents

À relancer **après chaque modification** de `equipe.yaml` :

```bash
source ~/.venvs/orchestrateur/bin/activate
python3 scripts/generer_agents.py
```

Résultat attendu : `10 agents générés dans .claude/agents`.

- Les fiches missions existantes ne sont **jamais écrasées** (ce sont des données vivantes). `--force` les réinitialise.
- Les agents d'un membre retiré du YAML sont supprimés.
- ⚠️ Si tu changes le `slug` d'un membre, renomme aussi sa fiche dans `orchestration/equipe/`.

### 5.3 Le cap du projet — `orchestration/PROJET.md`

La référence de l'agent directeur. À remplir **par le lead uniquement** :

- vision ;
- objectifs mesurables (O1, O2…) ;
- jalons datés (J1, J2…) ;
- hors-périmètre (ce que l'équipe ne doit pas faire) ;
- choix techniques figés ;
- règles de priorisation.

> Sans `PROJET.md` rempli, le directeur ne peut pas détecter de dérive.

### 5.4 Les missions — `orchestration/equipe/<slug>.md`

Une fiche par membre :

| ID | Mission | Poids | Avancement | Statut | Échéance | Issue / PR |
|----|---------|-------|------------|--------|----------|------------|
| M1 | Script d'attaque phase 1 | 3 | 60 % | en cours | 2027-01-15 | #12 |

- **Poids** : 1 à 5 (importance relative).
- **Statuts** : à faire · en cours · en revue · terminé · bloqué.
- Le lead fixe les missions ; l'avancement est mis à jour par le membre ou par `/orchestre`.

### 5.5 La grille YDays — `orchestration/grille-ydays.md`

7 critères pondérés (avancement, qualité technique, méthode git, équipe, alignement, autonomie, documentation), notés de 0 à 4.
Adapte-la à la grille officielle Ynov si besoin.

---

## 6. Lancement et commandes

### Démarrer

```bash
cwr
```

(ou manuellement : `cd <dépôt> && source ~/.venvs/orchestrateur/bin/activate && claude`)

### Commandes disponibles dans Claude Code

| Commande | Rôle | Écrit un fichier ? | Coût |
|----------|------|--------------------|------|
| `/cap` | Le directeur seul : le projet est-il sur le cap ? | Non | Faible |
| `/cap 2026-12-01` | Idem, depuis une date | Non | Faible |
| `/suivi <slug>` | Point sur un membre | Non (propose une mise à jour) | Faible |
| `/orchestre` | Point complet : tous les membres + directeur | Oui | **Élevé** (11 agents) |
| `/orchestre 2026-12-01` | Idem, sur une période choisie | Oui | **Élevé** |
| `/eval-ydays <slug>` | Évaluation YDays d'un membre | Oui | Moyen |
| `/eval-ydays tous` | Évaluations de toute l'équipe | Oui | **Élevé** |

Commandes utiles de Claude Code :

| Commande | Rôle |
|----------|------|
| `/agents` | Vérifie que les agents sont bien chargés |
| `!<commande>` | Lance une commande shell sans quitter Claude (ex. `!git status`) |
| `Shift+Tab` | Change de mode (validation manuelle / auto) |
| `/exit` | Quitte Claude Code |

On peut aussi interroger un agent directement :

```
utilise l'agent membre-noe-ondo-ella pour l'aider sur sa mission M2
```

### Premier lancement — ordre conseillé

1. `/agents` → les 11 agents apparaissent.
2. `/cap` → test rapide du directeur.
3. `/suivi <slug>` → vérifie que les commits d'un membre sont bien trouvés.
4. `/orchestre` → premier point complet.

### Rythme conseillé

- `/orchestre` **une fois par semaine**, avant le point d'équipe.
- `/cap` à tout moment en cas de doute sur la direction.
- `/eval-ydays tous` à l'approche de la soutenance.

---

## 7. Rapports produits

| Commande | Fichier |
|----------|---------|
| `/orchestre` | `orchestration/rapports/AAAA-MM-JJ.md` |
| `/eval-ydays` | `orchestration/rapports/eval-ydays-AAAA-MM-JJ.md` |
| `/orchestre` | mise à jour de `orchestration/equipe/<slug>.md` (dernier rapport, taux, historique) |

Contenu du rapport `/orchestre` :

1. Synthèse lead (5 lignes)
2. Tableau de bord (membre, rôle, taux, tendance, note YDays proposée, alerte)
3. Cap projet (rapport du directeur)
4. Rapports individuels

Les rapports **ne sont pas commités automatiquement** : relis-les, puis :

```bash
git add orchestration
git commit -m "[ADD] rapport point d'équipe AAAA-MM-JJ"
git push
```

> 🔒 Pour que les élèves ne voient pas les notes proposées, `.gitignore` contient :
> `orchestration/rapports/eval-ydays-*`

---

## 8. Arborescence

```
cyberwarroom-naobank/
├── .claude/
│   ├── agents/
│   │   ├── directeur-projet.md          # agent global (cap du projet)
│   │   └── membre-<slug>.md             # un agent par membre (généré)
│   └── commands/
│       ├── orchestre.md                 # /orchestre
│       ├── suivi.md                     # /suivi
│       ├── cap.md                       # /cap
│       └── eval-ydays.md                # /eval-ydays
├── orchestration/
│   ├── README.md                        # ce fichier
│   ├── PROJET.md                        # cap du projet (lead uniquement)
│   ├── equipe.yaml                      # équipe → source des agents
│   ├── grille-ydays.md                  # grille d'évaluation
│   ├── equipe/<slug>.md                 # fiches missions
│   └── rapports/                        # rapports datés
├── scripts/
│   ├── generer_agents.py                # génère les agents depuis equipe.yaml
│   └── lire_livrable.py                 # lit Excel / Word / PDF / PowerPoint
└── … (code du projet : attaque/, soc/, infra/, narratif/…)
```

---

## 9. Dépannage

| Symptôme | Cause probable | Solution |
|----------|----------------|----------|
| `externally-managed-environment` | `pip` lancé hors venv | `source ~/.venvs/orchestrateur/bin/activate` |
| `ModuleNotFoundError: yaml` / `openpyxl`… | venv non actif au lancement de `claude` | Quitte (`/exit`) et relance avec `cwr` |
| `claude: command not found` | PATH non mis à jour | Ajoute `~/.local/bin` au PATH (§ 4.2), nouveau terminal |
| `/orchestre` : commande inconnue | `.claude/commands/` absent ou mal placé | `ls .claude/commands`, relance `claude` depuis la racine du dépôt |
| `/agents` ne liste pas les membres | Agents dans `agents/` à la racine au lieu de `.claude/agents/` | `mv agents .claude/` |
| « aucun commit trouvé » pour un membre | E-mail ou identifiant faux dans `equipe.yaml` | `git shortlog -sne --all`, corrige, régénère |
| PR non trouvées | `gh` non connecté ou mauvais `github` | `gh auth status`, vérifie l'identifiant |
| Livrable « illisible » | Fichier protégé / corrompu / dépendance absente | Teste : `python3 scripts/lire_livrable.py <fichier>` |
| PDF « peu de texte » | PDF scanné | Normal : l'agent l'ouvre visuellement avec l'outil Read |
| Lenteur générale sous WSL | Dépôt dans `/mnt/c/…` | Clone le dépôt dans `~/` |
| `git push` refusé (`fetch first`) | Un membre a poussé avant toi | `git pull --rebase` puis `git push` |

Diagnostic Claude Code :

```bash
claude doctor
```

---

## 10. Réutiliser sur un autre projet

1. Copie `.claude/`, `orchestration/` et `scripts/` dans l'autre dépôt.
2. Modifie `projet:` et `membres:` dans `orchestration/equipe.yaml`.
3. Supprime les anciennes fiches de `orchestration/equipe/` et les rapports.
4. `python3 scripts/generer_agents.py`
5. Réécris `orchestration/PROJET.md`.

Les agents s'appellent toujours `membre-<slug>` : les commandes fonctionnent à l'identique.

---

## 11. Règles et garde-fous

- Les agents sont en **lecture seule sur le code** (outils `Read`, `Grep`, `Glob`, `Bash`). Seul `/orchestre` écrit, et uniquement dans `orchestration/`.
- **Rien n'est commité automatiquement** : le lead relit et commite.
- Toute affirmation s'appuie sur une **preuve** (hash de commit, n° de PR, chemin de fichier). Sans preuve → « non observé », jamais une supposition.
- Les notes YDays sont des **propositions** : la validation finale appartient à l'évaluateur.
- `PROJET.md` n'est modifié que par le lead.
- Convention de commit du dépôt : `[TAG] description` — `[ADD]`, `[DEL]`, `[FIX]`, `[MERGE]`…

---

*Maintenu par Yamao Cuzou — lead et évaluateur YDays du projet Cyber War Room.*