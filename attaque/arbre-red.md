# Arbre Red — 6 défis ordonnés, conditions de passage et minutage

> Issues #117 (arbre Red) et #118 (minutage). Les 12 étapes de `attaque/scenario/scenario-attaque-naobank.md` sont regroupées en **6 défis** : un défi se valide auprès de la white team avec une preuve, ce qui ouvre le défi suivant.

## 1. Les 6 défis

| Défi | Étapes | Objectif | Condition de passage (preuve à montrer à la white team) | Si le SOC bloque |
|---|---|---|---|---|
| R1 — Connaître la cible | 1, 2a | Trouver 10 informations et les services exposés de la DMZ | Liste des 10 informations + sortie Nmap de DMZ-WEB | — (on ne peut pas bloquer l'OSINT) ; un scan détecté donne +5 min aux SOC |
| R2 — Hameçonner | 3 | Obtenir les identifiants de Julien Perrin | Identifiants capturés sur INTERNET-SIM | Mail bloqué → **variante** : le traître B fournit un compte (indice laissé), ou nouvel essai après 5 min |
| R3 — Entrer | 4, 2b | Session sur PC-EMP-01 et carte du réseau interne | Capture de la session + liste des machines et ports internes | Poste isolé → le Red repasse par R2 (nouvelle cible : Marie Lefèvre) |
| R4 — Monter en privilèges | 5 | Root sur SRV-FICHIERS via le compte `svc-scan` | Sortie de `id` en root | Config corrigée → le Red continue **sans** root : les étapes 7 et 10 deviennent impossibles |
| R5 — S'installer et se propager | 6, 7, 8 | Règle de transfert, coupure des logs, accès au partage `Direction` | Règle visible, agent arrêté, fichier lu dans `Direction` | Compte isolé avant l'étape 8 → pas de saut à 1:00 |
| R6 — Frapper | 9, 10, 11 | Exfiltrer 200 Mo, détruire les sauvegardes, lancer l'impact | Fichier reçu sur INTERNET-SIM, sauvegardes supprimées, horloge à 0 | Flux coupé ou copie hors ligne protégée → la reprise reste possible pour les SOC |

```mermaid
flowchart LR
    R1["R1 Connaître la cible"] --> R2{"R2 Hameçonner"}
    R2 -- identifiants --> R3["R3 Entrer"]
    R2 -- mail bloqué --> V["Variante : compte du traître B"] --> R3
    R3 -- poste isolé --> R2
    R3 --> R4{"R4 Root sur SRV-FICHIERS"}
    R4 -- root --> R5["R5 S'installer et se propager"]
    R4 -- config corrigée --> R5b["R5 sans root (étapes 7 et 10 bloquées)"]
    R5 --> R6["R6 Frapper"]
    R5b --> R6
```

## 2. Minutage : défis placés sur les actes et l'horloge

| Défi | Heure de partie | Acte | Horloge (si aucun saut) | Saut déclenché par le Red |
|---|---|---|---|---|
| R1 | 0:20–0:45 | 1 | 3:00 → 2:35 | — |
| R2 | 0:45–0:50 | 1 | 2:35 → 2:30 | — |
| R3 | 0:50–1:20 | 2 | 2:30 → 2:00 | **3:00 → 2:00** si l'accès tient 5 min sans détection |
| R4 | 1:20–1:40 | 2 | — | — |
| *Pause* | 1:40–1:50 | — | figée | — |
| R5 | 1:50–2:35 | 3 | — | **2:00 → 1:00** si la latéralisation réussit |
| R6 | 2:35–3:15 | 3–4 | → 0 | Impact à 0 |

- **Erreur d'engagement** (action hors périmètre, machine de la régie touchée) : −5 min sur l'horloge, au profit des SOC.
- Un défi bloqué plus de 10 min : la white team donne un indice au Red (sans valider le défi).
