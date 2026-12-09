# CyberWarRoom — Grille de validation de la séance 4 (mercredi 6 janvier 2027)

> Référence : `docs/cahier-des-charges-v2.md` et `orchestration/PROJET.md`.
> Échelle par critère : **Validé** · **Partiel** · **Non atteint**.
> Un livrable compte seulement s'il est dans une PR vers `main` (branche `pôle/sujet`, commits `[TAG] description`).

## Objectif de la séance

**Jouer l'acte 1 de la Formation de bout en bout** : OSINT → scan externe → phishing → clic du ghost agent → détection par le SOC. À la fin de la journée, on sait ce qui bloque, combien de temps prend chaque étape réellement, et ce qu'il faut corriger avant de répéter les actes 1 et 2 le jeudi 7 janvier.

## Échéances avant la séance

| Date | Ce qui doit être fait |
| --- | --- |
| **Vendredi 18 décembre** | PR ouvertes nettoyées (conflits, noms réels, mentions Wazuh), décisions Infra (SIEM Elastic, Wi-Fi Red, budget RAM) |
| **Lundi 4 janvier** | Livrables de préparation poussés en PR |
| **Mardi 5 janvier** | Relecture de toutes les PR par Yamao |

## Critères par personne

### Avant la séance (livrables en PR)

| Personne | Travail attendu | Critère de qualité | Échéance | Où |
| --- | --- | --- | --- | --- |
| **Yamao** | Cahier des charges v2, arbre de décision maître, grille de la séance 4, inventaire de la salle | Versionnés dans le dépôt, cohérents avec `PROJET.md` | 18 déc. | `docs/`, `narratif/`, `infra/` |
| **Noé** | Fermer #16 · corriger #20 (fiche de traître anonyme, répliques remises) · trame des 4 actes | Aucun vrai nom · chaque acte a un déclencheur, un effet et une décision, cohérents avec `narratif/arbre-de-decision.md` | #20 : 18 déc. · trame : 4 janv. | `narratif/` (#20, puis `narratif/trame-4h`) |
| **Victor** | Kill chain des 12 étapes sur 4 h dans #12 · relecture de Van | 12 étapes, IDs ATT&CK, durée conforme au cahier des charges (§ 3.2), preuve attendue par étape | 4 janv. | `attaque/scenario/` (#12) |
| **Van** | Fiches de mission apprenant des étapes 1 (OSINT) et 3 (phishing) · liste des 10 informations à trouver | Une fiche = objectif, outils, indice si bloqué, preuve à fournir ; jouable en 20 min (OSINT) et 5 min (phishing) | 4 janv. | `attaque/missions/` (`hack/missions-acte1`) |
| **Kilian** | Chatbot : 8 refus + 3 refus tout public · faux profils d'employés pour l'OSINT | 100 % fictif · relu par Noé · aucune demande ni offre d'argent | 4 janv. | `fake-data/` (`data/chatbot`) |
| **Séverin** | Conflit `soc/NOTES.md` résolu avec Arsène · détection et mauvaise config adaptées à Elastic · détections des 12 étapes avec leur fenêtre par acte | Une ligne par étape, numérotée 1 à 12 ; fenêtre = l'acte où la détection doit sortir | 18 déc. · 4 janv. | `soc/` (#9) |
| **Arsène** | Mention « SIEM-WAZUH » retirée · règles des étapes 1 à 4 dans Elastic Security | Chaque règle se déclenche sur un log rejoué ; IDs ATT&CK du cahier des charges | 18 déc. · 4 janv. | `soc/` (#19) |
| **Alexandre** | `vms.yml` selon le budget du cahier des charges (§ 2.1) · DMZ et Internet simulé dans l'Ansible et le pfSense · séparation du Red sur le Wi-Fi · mapping des 4 actes + JPO dans #15 | Ansible rejouable · ≤ 27 Go de RAM · aucune IP publique · Red isolé du SOC | 18 déc. (Wi-Fi, SIEM) · 4 janv. | `infra/` (#15, `infra/dmz-acte1`) |
| **Adrian** | Besoins vs capacité (budget retenu) · liste des machines dans le dépôt · temps de rollback et débit mesurés · nom d'hôte réel retiré | Mesures notées avec la commande utilisée (`ethtool`, `iperf3`, `time qm rollback`) ; manques signalés à Alexandre | 18 déc. | `infra/` (#13) |
| **Tony** | Liste des faux employés dans le dépôt · prototype de ghost agent qui ouvre le mail de phishing et saisit des identifiants | Le clic apparaît dans les logs du serveur mail ; script présent dans `main` après fusion | 4 janv. | `ghost-agents/` (`ghost/clic-phishing`) |

### Pendant la séance

| Créneau | Qui | Critère de réussite |
| --- | --- | --- |
| 9 h 30–12 h 30 | Alexandre, Adrian | Le labo de l'acte 1 (pare-feu, DMZ, mail, 1 poste, SIEM, Internet simulé) démarre en une commande ; snapshot « état initial » pris |
| 9 h 30–12 h 30 | Tony | Clic automatique du ghost agent visible dans les logs |
| 9 h 30–12 h 30 | Victor, Van | Fiches des étapes 1 à 3 jouées par Victor sur la Kali en moins de 30 min |
| 9 h 30–12 h 30 | Séverin, Arsène | Alertes « scan » et « phishing » visibles dans Kibana ; fiches de réponse SOC A et SOC B de l'acte 1 écrites |
| 9 h 30–12 h 30 | Noé, Kilian | Enveloppes de rôles, indices de l'acte 1, répliques de Naoriste (3:00 et 2:00), contenus JPO prêts |
| 13 h 30–15 h 30 | Toute l'équipe | **Test de bout en bout de l'acte 1** joué sans intervention technique hors white team ; chronométrage réel de chaque étape noté |
| 15 h 30–16 h 30 | Chaque pôle | Chaque blocage relevé a une PR de correction ou une issue |
| 16 h 30–17 h 00 | Toute l'équipe | Tâches de la séance 5 attribuées |

## KPI de la séance (rendu, méthode, implication)

| Axe | Indicateur | Cible |
| --- | --- | --- |
| Rendu | Étapes de l'acte 1 jouées de bout en bout | 3 sur 3 (OSINT, scan externe, phishing + détection) |
| Rendu | PR ouvertes avant la séance fusionnées ou closes | 100 % au 6 janvier, 17 h |
| Méthode | Commits au format `[TAG] description` sur la période | 100 % |
| Méthode | Livrables en Markdown (pas de lien Notion seul, pas de .docx sans version .md) | 100 % |
| Implication | Chaque membre a au moins une PR ou une review sur la période | 10 sur 10 |
| Implication | Présence et rôle tenu pendant le test de l'acte 1 | Évalué individuellement par le lead |

## Hors critères (rappels du cap)

Aucun vrai nom ni vraie donnée · aucun DDoS ni wiper réel · pas de Microsoft 365 ni d'OAuth · pas d'OpenBAS ni de Caldera · un seul SIEM (Elastic).
