---
description: Lance un point d'équipe complet — un agent par membre en parallèle, puis le directeur de projet, puis un rapport consolidé.
argument-hint: "[depuis AAAA-MM-JJ] (optionnel)"
---

Tu es l'**orchestrateur** du projet. Période analysée : depuis `$ARGUMENTS` si fourni, sinon depuis la date du dernier fichier de `orchestration/rapports/` (à défaut, 14 derniers jours).

## Étapes

1. **Préparation** — lis `orchestration/equipe.yaml` pour la liste des membres. Fais `git fetch --all` si un remote existe.

2. **Agents membres (en parallèle)** — lance en une seule fois, avec l'outil Agent, un agent `membre-<slug>` pour **chaque** membre du YAML.
   Consigne à chacun : « Point de suivi depuis <date>. Produis ton rapport au format obligatoire. »

3. **Directeur de projet** — une fois tous les rapports reçus, lance l'agent `directeur-projet` en lui transmettant **l'intégralité** des rapports membres dans sa consigne.

4. **Rapport consolidé** — écris `orchestration/rapports/<AAAA-MM-JJ>.md` :
   ```
   # Point d'équipe — <date> (période : <début> → <fin>)

   ## Synthèse lead (5 lignes max)
   ## Tableau de bord
   | Membre | Rôle | Taux d'avancement | Tendance | Note YDays proposée | Alerte |
   ## Cap projet
   <rapport du directeur-projet>
   ## Rapports individuels
   <chaque rapport membre, dans l'ordre du YAML>
   ```

5. **Mise à jour des fiches** — dans chaque `orchestration/equipe/<slug>.md`, mets à jour uniquement :
   la ligne « Dernier rapport », la ligne « Taux d'avancement global » (valeur **vérifiée**), et ajoute une ligne à l'Historique.
   Ne touche pas aux missions elles-mêmes.

6. **Réponse finale** — affiche uniquement la synthèse lead, le tableau de bord et les « Décisions à prendre par le lead ».

Ne commite rien : le lead relit puis commite lui-même (`[ADD] rapport point d'équipe <date>`).
