# Mapping phases → services physiques

Mapping entre les moments du scénario Nao Bank (CyberWarRoom) et les services physiques déclenchés : horloge, écrans, audio, téléphone, FAX, lumières et chatbot. Aligné sur le cahier des charges v2 (§ 3.2 pour la Formation, § 4 pour la JPO).

> **Hypothèse** : bus d'événements de type MQTT (VM ou conteneur `CWR-BUS`), avec un topic par service. Si la stack est différente (WebSocket, HTTP, GPIO direct), seul le format du signal change, pas le mapping.
>
> **Le chatbot est celui de Naoriste** (le collectif attaquant) : il refuse tout, ne donne jamais de prix ni d'aide. Ce n'est ni un assistant SOC ni la taupe. **Traîtres et défenseurs jouent dans la même partie** : il n'y a pas de « mode traître » séparé ; les indices des traîtres sont libérés par la white team pendant la partie.

## 1. Formation 4 h — moments et services

| Heure | Moment (étape) | Horloge | Écrans | Audio / téléphone | FAX | Lumières | Chatbot Naoriste | Signal Blue (retour vers la régie) |
|---|---|---|---|---|---|---|---|---|
| 0:00–0:20 | Brief | **3:00:00 figée** | Écran d'accueil Nao Bank | Ambiance SOC discrète | Veille | Normales | Désactivé | — |
| 0:20–0:50 | Acte 1 — Reconnaissance (1 OSINT, 2a scan, 3 phishing) | Démarre (`clock/start`) | Kibana, fiche Naoriste | Bip d'alerte légère | Revendication de Naoriste | Normales | Actif : refus courts | Détection validée par la white team → `clock/add` +5 min |
| 0:50–1:05 | Acte 2 — Accès initial (4) | **Saut à 2:00:00** si l'accès tient 5 min sans détection | Manifeste vidéo de Naoriste | Alerte moyenne | — | Tamisées | Actif | Poste isolé / mot de passe réinitialisé → white team |
| 1:05–1:40 | Acte 2 — Scan interne, mauvaise config (2b, 5) | Continue | Alertes Kibana | Alerte moyenne | — | Tamisées | Actif | Indice 1 des traîtres libéré (white team) |
| 1:40–1:50 | Pause | **Figée** (`clock/pause`) | Écran pause | Coupé | — | Normales | Désactivé | — |
| 1:50–2:15 | Acte 3 — Persistance, évasion (6, 7) | Reprend | Alertes mail | **Téléphone : message vocal de Naoriste** | — | Tamisées | Actif | Règle de transfert supprimée → white team · indice 2 |
| 2:15–2:35 | Acte 3 — Latéralisation (8) | **Saut à 1:00:00** si réussie | Alertes internes | Alarme | — | Orange | Actif, plus agressif | Compte isolé → white team |
| 2:35–2:50 | Acte 3 — Exfiltration (9) | Continue | Graphe du volume sortant | Alarme | **Extrait « exfiltré » + manifeste** | Orange | Actif | Flux sortant coupé → white team |
| 2:50–3:15 | Acte 4 — Sauvegardes, impact (10, 11) | Vers 0 | Alerte critique sauvegarde, écran rançon à 0 | Alarme critique en boucle | — | **Rouges** si l'horloge atteint 0 | Exige la rançon, refuse toute négociation | Indice 3 · plan de reprise déclenché |
| 3:15–3:25 | Reprise (12, RTO 10 min) | Chronomètre du RTO (`clock/start` 600 s) | Écran restauration | Tension | — | Rouges → **vertes** si restauré | Désactivé | **Restauration terminée → `clock/stop`**, lumières vertes |
| 3:25–4:00 | Démasquage et débrief | Arrêtée | Écran victoire ou échec, score | Jingle de fin | Rapport final (option) | Vertes ou rouges | Désactivé | — |

## 2. JPO 10 min — moments et services

| Temps | Horloge | Moment | Écrans | Audio / téléphone | FAX | Lumières | Chatbot Naoriste | Signal visiteur |
|---|---|---|---|---|---|---|---|---|
| 0:00–1:00 | 10:00 figée | Accueil | Écran d'accueil | Ambiance | — | Normales | Désactivé | — |
| 1:00–4:00 | 10 → 5 | Accès | Rejeu du phishing, manifeste vidéo tout public | Bip | — | Tamisées | Désactivé | — |
| 4:00–7:00 | 5 → 1 | Pression | Écran d'alerte | Téléphone qui sonne | Rançon tout public | Tamisées | **Mode tout public** : refus courts, jamais de prix | Le visiteur écrit au chatbot |
| 7:00–8:00 | 1 → 0 ou arrêt | Reprise | Deux boutons : **Payer** / **Restaurer** | Tension | — | **Restaurer** = vertes, horloge arrêtée · **Payer** = horloge à 0, rouges | Désactivé | Bouton cliqué → `nao/jpo/choice` |
| 8:00–10:00 | — | Débrief | 3 leçons | Jingle | — | Normales | Désactivé | Remise à zéro en moins d'1 min (`nao/reset`) |

## 3. Signaux techniques par service

| Service | Topic (déclencheur) | Payload (exemple) | Effet attendu |
|---|---|---|---|
| Horloge | `nao/clock/start` · `pause` · `stop` · `set` · `add` | `{"duration_s": 10800}` (Formation, 3 h) · `{"duration_s": 600}` (JPO ou RTO) · `{"set_s": 7200}` (saut à 2:00) · `{"add_s": 300}` | Lance, fige, arrête, fait sauter ou rallonge le compte à rebours |
| Écrans | `nao/screen/scene` | `{"screen": "A", "scene": "siem_alerts"}` | Change la scène affichée |
| Audio | `nao/audio/play` · `nao/audio/stop` | `{"track": "alarm_critical", "loop": true, "volume": 0.8}` | Joue ou coupe une piste |
| Téléphone | `nao/phone/ring` | `{"message": "naoriste_vocal_1"}` | Fait sonner et joue le message vocal |
| FAX | `nao/fax/print` | `{"doc": "claim_naoriste"}` | Imprime le document correspondant |
| Chatbot | `nao/chatbot/mode` | `{"mode": "off" \| "naoriste" \| "naoriste_public"}` | Active le chatbot de Naoriste (Formation) ou sa version tout public (JPO) |
| Lumières | `nao/lights` | `{"color": "normal" \| "dim" \| "orange" \| "red" \| "green"}` | Ambiance selon le moment |
| Signal Blue | `nao/blue/event` | `{"type": "detection_validated" \| "restore_done", "team": "A" \| "B"}` | Envoyé par la white team (ou par le bouton « Restaurer » en JPO) ; la régie ajuste l'horloge et les lumières |
| Global | `nao/phase` | `{"format": "formation" \| "jpo", "act": 0..4, "step": "1".."12" \| "end"}` | Chaque service s'abonne et réagit selon sa ligne des tableaux 1 et 2 |

## 4. Règles de cohérence

- **Aucun effet avant son moment** : le message vocal n'arrive qu'à l'acte 3, le FAX d'exfiltration qu'à l'étape 9.
- **Les sauts d'horloge sont conditionnels** : 3:00 → 2:00 et 2:00 → 1:00 ne se déclenchent que si le Red réussit (décision de la white team).
- **Les indices des traîtres** sont libérés par la white team (indices 1, 2 et 3), jamais par le chatbot.
- **Les lumières vertes** n'apparaissent qu'après une restauration réussie (signal `restore_done`).
- **JPO** : pas de traître, pas de SIEM en direct, rien d'effrayant.

> L'ancien fichier `mapping_phases_services.xlsx` décrivait l'ancienne version (horloge de 10 min, modes Normal / Traître séparés). Il est retiré : ce fichier Markdown fait référence. Il peut être régénéré à partir de ces tableaux si besoin.
