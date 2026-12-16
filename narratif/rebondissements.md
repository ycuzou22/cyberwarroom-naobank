 # REBONDISSEMENTS — NAO BANK

## Objectif

Introduire des événements inattendus afin de rendre l'enquête plus dynamique, maintenir la pression sur les joueurs et faire progresser l'histoire.

### 1. Fausse alerte de sécurité
**Phase :** 1 — Accès initial.

Une alerte inhabituelle apparaît dans le système de supervision. Après vérification, les joueurs découvrent qu'il s'agit d'une activité légitime.

**Effet attendu :** obliger les équipes à vérifier les alertes avant de prendre une décision.

### 2. Accusation d'un prestataire externe
**Phase :** 1 — Accès initial.

Des éléments semblent désigner un prestataire externe comme responsable de l'incident.

**Effet attendu :** introduire une fausse piste. En Formation, cette accusation peut être exploitée par un traître pour détourner l'enquête.

### 3. Découverte d'un compte compromis
**Phase :** 2 — Escalade.

Les journaux du SIEM révèlent des connexions inhabituelles associées à un compte utilisateur.

**Effet attendu :** permettre aux joueurs d'identifier une compromission et de proposer une mesure de confinement.

### 4. Alerte critique sur les sauvegardes
**Phase :** 2 — Escalade.

Une alerte indique que les sauvegardes de Nao Bank sont menacées par les activités des Naoristes.

**Effet attendu :** obliger les équipes à prioriser la protection des sauvegardes et à coordonner leur réponse.

### 5. Découverte d'une communication suspecte
**Phase :** 3 — Révélation.

Une communication fictive entre un membre du SOC et un membre des Naoristes est retrouvée pendant l'investigation.

**Effet attendu :** donner aux joueurs un nouvel indice pour identifier une éventuelle complicité interne.

### 6. Révélation de la taupe
**Phase :** 3 — Révélation.

Les joueurs recoupent les connexions inhabituelles, les alertes non remontées et la communication suspecte. Les éléments permettent de mettre en évidence l'implication de la taupe.

**Effet attendu :** conclure l'enquête sur les traîtres (Formation) en permettant aux joueurs de justifier leur accusation à partir de preuves concordantes.

---

## Placement dans la partie (Formation 4 h)

| # | Rebondissement | Acte / heure | Rattaché à | Déclenché par | Visible dans le SIEM ? |
|---|---|---|---|---|---|
| 1 | Fausse alerte de sécurité | Acte 1, ≈ 0:40 | Étape 2a (scan externe) ; le traître A peut la déclasser | Logs du scan + white team | Oui |
| 2 | Accusation d'un prestataire externe | Acte 1–2, ≈ 0:50 | Étape 3 (mail signé « prestataire », fausse piste n° 2 du Red) | Parole du traître | Non |
| 3 | Découverte d'un compte compromis | Acte 2, ≈ 1:00 | Étape 4 (accès initial) | Alerte Elastic | Oui |
| 4 | Alerte critique sur les sauvegardes | Acte 4, ≈ 2:55 | Étape 10 · service CWR : alarme critique | Alerte Elastic + `nao/audio/play` | Oui |
| 5 | Découverte d'une communication suspecte | Acte 3–4 | Indice 3 des traîtres · service CWR : FAX ou papier | White team | Non |
| 6 | Révélation de la taupe | Démasquage, 3:25 | D9 de l'arbre de décision | Game master | Partiellement |

En **JPO**, seuls les rebondissements 3 (« un collègue a cliqué ») et 4 (rançon et sauvegarde) sont joués, en version tout public.

## Conclusion

Ces six rebondissements permettent de rythmer l'expérience, de renforcer la progression de l'attaque et de donner aux joueurs des éléments concrets pour prendre leurs décisions.