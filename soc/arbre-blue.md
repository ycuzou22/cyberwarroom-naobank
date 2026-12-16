# Arbre Blue — décisions des SOC, conséquences sur l'horloge, points de non-retour

> Issues #88 (décisions par phase), #54 (actions et conséquences chiffrées), #89 (points de non-retour), #55 (détection ↔ rebondissement), #56 (intégration à la trame).
> Raccordé à `narratif/arbre-de-decision.md` (D1 à D9) et aux règles de `soc/comparatif-siem-regles.md`. Horloge de la Formation : 3:00:00, +5 min par détection validée, sauts à 2:00 et 1:00.

## 1. Décisions par acte (branches réussite / échec)

| Acte | Point | Décision SOC | Branche réussite → effet | Branche échec → effet | Qui |
|---|---|---|---|---|---|
| 1 | D1 | Qualifier l'alerte de scan externe (étape 2a) | +5 min | Le Red continue sans bruit | SOC A |
| 1 | D2 | Bloquer le mail piégé avant le clic (étape 3) | +5 min, le Red doit passer par le compte du traître B | Identifiants volés | SOC B |
| 2 | D3 | Détecter l'accès initial en moins de 5 min (étape 4) | Poste isolé, +5 min | **Saut 3:00 → 2:00** (−1 h) | SOC A puis SOC B |
| 2 | — | Repérer le scan interne (étape 2b) | +5 min | Le Red cartographie le réseau | SOC A |
| 2 | D4 | Corriger la mauvaise configuration (étape 5) | Le Red perd son accès élevé ; les étapes 7 et 10 deviennent beaucoup plus dures | Le Red garde root sur SRV-FICHIERS | SOC B |
| 3 | — | Supprimer la règle de transfert (étape 6) | +5 min | Fuite continue des mails | SOC B |
| 3 | — | Voir le trou de journalisation (étape 7) | +5 min | Le Red agit sans être vu jusqu'à la fin de l'acte | SOC A |
| 3 | D5 | Isoler le compte avant la latéralisation (étape 8) | +5 min, +10 points SOC | **Saut 2:00 → 1:00** (−1 h) | SOC B |
| 3 | — | Couper le flux sortant (étape 9) | Exfiltration arrêtée avant 200 Mo, pas de FAX | FAX de l'extrait exfiltré | SOC B |
| 4 | D6 | Protéger la copie hors ligne (étape 10) | La restauration reste possible | Restauration impossible | SOC B |
| 4 | D7 | Contenir avant que l'horloge atteigne 0 | Incident contenu : victoire | Impact (étape 11) | SOC A + B |
| 4 | D8 | Restaurer en 10 min ou moins (étape 12) | Victoire par la reprise | Victoire du Red | SOC B |
| Fin | D9 | Accuser un traître avec au moins une preuve | +10 points | Victoire des traîtres ; malus si accusation à tort | SOC A + B |

## 2. Actions concrètes et conséquences chiffrées

| Action du SOC | Outil | Conséquence sur l'horloge | Conséquence sur le score |
|---|---|---|---|
| Qualifier une alerte (vrai positif expliqué à la white team) | Kibana, Elastic Security | +5 min (plafonné au palier précédent) | +2 points SOC |
| Classer à tort en faux positif une vraie alerte | Kibana | 0 | −2 points SOC |
| Isoler un poste | Bureau à distance, pfSense | +5 min si fait avant le saut | +3 points |
| Réinitialiser un mot de passe | Webmail, annuaire | 0 | +1 point |
| Supprimer une règle de transfert | Webmail | +5 min | +2 points |
| Corriger la mauvaise configuration | SSH sur SRV-FICHIERS | +5 min | +5 points |
| Protéger la copie hors ligne | SRV-SAUVEGARDE | 0 | +5 points (et la victoire reste possible) |
| Restaurer dans le RTO | SRV-SAUVEGARDE | Horloge arrêtée | +10 points |
| Isoler une machine saine par erreur | — | −5 min | −2 points |

Les 40 points du SOC (cahier des charges § 3.3) sont répartis à parts égales entre SOC A et SOC B, avec un plafond de 20 chacun.

## 3. Points de non-retour par palier et comment les éviter

| Palier | Point de non-retour | Pourquoi on ne revient pas en arrière | Comment l'éviter |
|---|---|---|---|
| 3:00 → 2:00 | Accès initial tenu 5 min sans détection | Le saut d'horloge n'est jamais annulé | Surveiller les connexions anormales dès 0:50, double lecture des alertes (contre le traître A) |
| 2:00 → 1:00 | Latéralisation réussie | Le Red a 2 comptes et l'accès au partage `Direction` | Isoler le compte compromis dès que la règle de transfert est vue (étape 6) |
| Avant l'acte 4 | Copie hors ligne non protégée au début de l'étape 10 | Sans copie saine, le RTO est impossible | Vérifier la copie hors ligne **dès la pause**, sans attendre l'alerte |
| 1:00 → 0 | Aucun containment validé | L'impact est déclenché automatiquement à 0 | Prioriser : couper le flux sortant et isoler SRV-FICHIERS plutôt que tout analyser |

## 4. Détection ↔ rebondissement (narratif)

| Rebondissement (`narratif/rebondissements.md`) | Acte | Alerte qui le rend visible | Visible dans le SIEM ? |
|---|---|---|---|
| 1. Fausse alerte de sécurité | 1 | Alerte de scan déclassée par le traître A | Oui (historique de l'alerte : qui l'a fermée) |
| 2. Accusation d'un prestataire externe | 1–2 | Aucune : c'est une parole du traître | **Non**, réfuté en croisant les connexions |
| 3. Découverte d'un compte compromis | 2 | Connexion anormale + processus suspect (étape 4) | Oui |
| 4. Alerte critique sur les sauvegardes | 4 | Suppression de fichiers sur SRV-SAUVEGARDE (étape 10) | Oui |
| 5. Découverte d'une communication suspecte | 3–4 | Aucune : indice 3 libéré par la white team | **Non**, indice papier |
| 6. Révélation de la taupe | Démasquage | Corrélation : connexions du compte du traître + alertes mal remontées | Partiellement |

Les rebondissements 2 et 5 sont **invisibles** dans le SIEM : ils se jouent par la discussion et les indices, pas par une alerte.

## 5. Intégration à la trame

L'arbre Blue suit les 4 actes de `narratif/arbre-de-decision.md` : les fenêtres de détection sont celles des actes (acte 1 : 0:20–0:50, acte 2 : 0:50–1:40, acte 3 : 1:50–2:50, acte 4 : 2:50–3:25). Chaque point D a ici une décision SOC, une action et une conséquence chiffrée. La fiche de réponse SOC A / SOC B (tâche S4, #94) déclinera chaque ligne en procédure.
