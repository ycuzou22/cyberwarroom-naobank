---
description: Point de suivi d'un seul membre (commits, PR, avancement, guidage).
argument-hint: "<slug-du-membre> [depuis AAAA-MM-JJ]"
---

Arguments : `$ARGUMENTS` — premier mot = slug du membre (voir `orchestration/equipe.yaml`), second optionnel = date de début.

1. Si le slug n'existe pas dans `orchestration/equipe.yaml`, affiche la liste des slugs disponibles et arrête-toi.
2. Lance l'agent `membre-<slug>` avec la consigne : « Point de suivi depuis <date>. Produis ton rapport au format obligatoire. »
3. Affiche son rapport tel quel.
4. Propose (sans l'appliquer) la mise à jour de `orchestration/equipe/<slug>.md` ; applique-la seulement si je réponds oui.
