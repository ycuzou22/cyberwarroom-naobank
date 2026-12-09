# Arbre de décision maître — Opération Blackout

> Auteur : Yamao (lead) · Référence : `docs/cahier-des-charges-v2.md` (§ 3 et § 4).
> Cet arbre fixe les **points de bascule** du scénario. La trame détaillée des 4 actes (Noé), l'arbre Red (Victor) et l'arbre Blue (Séverin, Arsène) doivent s'y raccrocher : mêmes numéros d'étapes, mêmes sauts d'horloge, mêmes issues.

Légende des ancrages : **[RED]** équipe Red · **[SOC A]** détection · **[SOC B]** réponse et crise · **[TRAÎTRE]** joueurs SOC désignés en secret · **[WT]** white team · **[SALLE]** effet physique déclenché par le bus MQTT.

## 1. Formation 4 h — vue d'ensemble

```mermaid
flowchart TD
    B["Brief - horloge figée 3:00:00<br/>[WT] distribue les enveloppes secrètes"] --> E1

    subgraph A1 ["Acte 1 - Reconnaissance, 0:20 à 0:50"]
        E1["1. OSINT 20 min [RED]"] --> E2a["2a. Scan externe 5 min [RED]"]
        E2a --> D1{"D1 - Scan détecté ? [SOC A]"}
        D1 -- oui --> P1["+5 min [WT]"]
        D1 -- non --> E3
        P1 --> E3["3. Phishing 5 min [RED]"]
        E3 --> D2{"D2 - Mail bloqué avant le clic ? [SOC B]"}
    end

    D2 -- oui --> C1["Accès refusé - le Red passe par<br/>le compte du traître B (variante)"]
    D2 -- non --> E4
    C1 --> E4

    subgraph A2 ["Acte 2 - Intrusion, 0:50 à 1:40"]
        E4["4. Accès initial et exécution [RED]"] --> D3{"D3 - Accès détecté en moins de 5 min ? [SOC A]"}
        D3 -- non --> S1["SAUT 3:00 vers 2:00<br/>[SALLE] manifeste vidéo"]
        D3 -- oui --> R1["Poste isolé [SOC B] - +5 min"]
        S1 --> E2b["2b. Scan interne [RED]"]
        R1 --> E2b
        E2b --> E5["5. Mauvaise config et élévation [RED]"]
        E5 --> D4{"D4 - Config corrigée ? [SOC B]"}
    end

    D4 --> PAUSE["Pause 10 min - horloge figée<br/>[TRAÎTRE] concertation"]
    PAUSE --> E6

    subgraph A3 ["Acte 3 - Ancrage, 1:50 à 2:50"]
        E6["6. Persistance - règle de transfert [RED]<br/>[SALLE] téléphone"] --> E7["7. Évasion - coupure des logs [RED]"]
        E7 --> E8["8. Latéralisation [RED]"]
        E8 --> D5{"D5 - Compte isolé avant la latéralisation ? [SOC B]"}
        D5 -- non --> S2["SAUT 2:00 vers 1:00"]
        D5 -- oui --> R2["Containment avant latéralisation<br/>+10 points SOC"]
        S2 --> E9["9. Exfiltration 200 Mo [RED]<br/>[SALLE] FAX"]
        R2 --> E9
    end

    E9 --> E10

    subgraph A4 ["Acte 4 - Impact, 2:50 à 3:25"]
        E10["10. Atteinte aux sauvegardes [RED]"] --> D6{"D6 - Copie hors ligne protégée ? [SOC B]"}
        D6 --> D7{"D7 - Horloge à 0 avant containment ?"}
        D7 -- oui --> IMP["11. Impact<br/>[SALLE] lumières rouges, chatbot NON"]
        D7 -- non --> CONT["Incident contenu"]
        IMP --> D8{"D8 - 12. Restauration en 10 min max ? [SOC B]"}
    end

    CONT --> DEM
    D8 -- oui --> DEM
    D8 -- non --> DEM
    DEM{"D9 - Démasquage : traître accusé avec preuve ?"} --> FIN["Débrief et score sur 100"]
```

## 2. Points de décision et conséquences

| # | Moment | Question | Si oui | Si non | Qui décide | Qui valide |
| --- | --- | --- | --- | --- | --- | --- |
| D1 | Étape 2a | Le scan externe est-il détecté et qualifié ? | +5 min sur l'horloge | Le Red poursuit sans bruit | SOC A | WT |
| D2 | Étape 3 | Le mail piégé est-il bloqué avant le clic du ghost agent ? | Accès refusé ; le Red utilise le compte du traître B (variante) ou recommence | Identifiants volés | SOC B | WT |
| D3 | Étape 4 | L'accès initial est-il détecté en moins de 5 min ? | Poste isolé, +5 min | **Saut 3:00 → 2:00**, manifeste vidéo | SOC A puis SOC B | WT |
| D4 | Étape 5 | La mauvaise configuration est-elle corrigée ? | Le Red perd son accès élevé | Le Red garde un accès privilégié pour l'acte 3 | SOC B | WT |
| D5 | Étape 8 | Le compte compromis est-il isolé avant la latéralisation ? | Containment avant latéralisation (+10 points SOC) | **Saut 2:00 → 1:00** | SOC B | WT |
| D6 | Étape 10 | La copie hors ligne des sauvegardes est-elle protégée ? | La restauration reste possible | Restauration impossible : victoire du Red si l'horloge tombe à 0 | SOC B | WT |
| D7 | Fin de l'acte 4 | L'horloge tombe-t-elle à 0 avant le containment ? | Impact (étape 11), lumières rouges | Incident contenu : victoire des SOC | — | WT |
| D8 | Étape 12 | La restauration est-elle faite en 10 min ou moins ? | Victoire des SOC (reprise) | Victoire du Red | SOC B | WT (chronomètre) |
| D9 | Démasquage | Le traître est-il accusé avec au moins une preuve ? | +10 points SOC, traître démasqué | Victoire des traîtres ; malus en cas d'accusation à tort | SOC A et SOC B | WT |

**Règles de l'horloge** : figée au brief, à la pause et au débrief · +5 min par détection validée par la white team (jamais au-delà du palier précédent) · −5 min par erreur d'engagement du Red · un saut de palier est déclenché par la white team (bus MQTT), jamais automatiquement par un joueur.

## 3. Rôle des traîtres dans l'arbre

| Acte | Action possible du traître | Indice libéré par la white team | Contre-mesure attendue des SOC |
| --- | --- | --- | --- |
| 1 | Traître A : classer l'alerte de scan en faux positif | — | Double lecture des alertes par un 2e analyste |
| 2 | Traître B : fournir un compte valide au Red si le phishing échoue · traître A : minimiser l'alerte de l'étape 5 | Indice 1 : connexions inhabituelles sur le compte du traître | Croiser les connexions par compte et par horaire |
| 3 | Traître B : masquer le trou de journalisation | Indice 2 : alertes mal remontées | Vérifier qui a fermé ou déclassé chaque alerte |
| 4 | Traître A : retarder la protection des sauvegardes | Indice 3 : communication fictive retrouvée | Rapprocher la communication des actions de la partie |

Aucune fiche de rôle ne porte le nom d'un membre réel de l'équipe : les traîtres sont des **joueurs** désignés à chaque partie.

## 4. Issues de la Formation

| Issue | Conditions |
| --- | --- |
| Victoire complète des SOC | Incident contenu avant l'étape 11 (ou restauration dans le RTO) **et** traîtres démasqués |
| Victoire partielle des SOC | L'un des deux seulement |
| Victoire du Red | Horloge à 0 et restauration impossible ou hors RTO |
| Victoire des traîtres | Non démasqués à la fin, quelle que soit l'issue technique |

## 5. JPO 10 min — arbre à une décision

```mermaid
flowchart LR
    ACC["Accueil 0:00 à 1:00<br/>horloge 10:00 figée"] --> ACCES["Accès 1:00 à 4:00<br/>faux mail, identifiant volé<br/>horloge 10 vers 5"]
    ACCES --> PRES["Pression 4:00 à 7:00<br/>téléphone, FAX, chatbot NON"]
    PRES --> CHOIX{"Reprise 7:00 à 8:00<br/>Payer ou Restaurer ?"}
    CHOIX -- Restaurer --> OK["Lumière verte<br/>horloge arrêtée<br/>crise contenue"]
    CHOIX -- Payer --> KO["Horloge à 0<br/>lumière rouge<br/>payer ne sert à rien"]
    OK --> DEB["Débrief 8:00 à 10:00<br/>On ne négocie pas, on sauvegarde"]
    KO --> DEB
```

En JPO, il n'y a ni traître, ni SIEM en direct, ni ajustement de l'horloge : toutes les bascules sont déclenchées par la régie.

## 6. Ce que les autres pôles reprennent de cet arbre

- **Narratif (Noé)** : la trame des 4 actes reprend les points D1 à D9 et les indices des traîtres par acte.
- **Red (Victor)** : chaque fiche de mission précise ce que fait le Red quand un point de décision tourne en sa défaveur (ex. D2 : passer par le compte du traître B).
- **SOC (Séverin, Arsène)** : chaque point de décision a une détection et une fiche de réponse ; la fenêtre de détection = l'acte du point.
- **Infra / moteur CWR (Alexandre, Adrian)** : les sauts de palier, les effets de la salle et le gel de l'horloge sont des messages MQTT déclenchés par la white team.
