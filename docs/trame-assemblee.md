# Trame assemblée — chaque étape a sa détection Blue

> Issues #127 (trame assemblée : chaque étape a sa détection Blue) et #129 (déclencheur, effet et décision par phase). Assemble `attaque/scenario/scenario-attaque-naobank.md` (Red), `soc/detection-severin.md` et `soc/comparatif-siem-regles.md` (Blue), `narratif/arbre-de-decision.md` et `narratif/phase-scenario.md` (narratif).

## 1. Étape par étape (Formation 4 h)

| Heure | Étape | Ce que fait le Red | Détection Blue (règle Elastic) | Décision | Récit / salle |
|---|---|---|---|---|---|
| 0:20 | 1 OSINT | 10 informations sur le site public | Consultations répétées du site (info) | — | FAX de revendication |
| 0:40 | 2a Scan externe | Nmap sur la DMZ | Scan de ports > 20 ports/min | D1 | Rebondissement 1 (fausse alerte) |
| 0:45 | 3 Phishing | Mail usurpant Laurent Marchand | Mail avec lien externe + clic | D2 | Rebondissement 2 (le prestataire) |
| 0:50 | 4 Accès initial | Session sur PC-EMP-01, script | Connexion anormale + PowerShell suspect | D3 → saut à 2:00 | Manifeste vidéo ; rebondissement 3 |
| 1:05 | 2b Scan interne | Ports internes, annuaire | Balayage interne > 10 machines/min | — | Indice 1 des traîtres |
| 1:20 | 5 Mauvaise config | `svc-scan` → root sur SRV-FICHIERS | Élévation de privilèges (sudo) | D4 | — |
| 1:50 | 6 Persistance | Règle de transfert | Nouvelle règle de transfert externe | — | Message vocal de Naoriste |
| 2:05 | 7 Évasion | Arrêt de l'Elastic Agent | Agent silencieux (Fleet) | — | Indice 2 |
| 2:15 | 8 Latéralisation | Mail interne, partage `Direction` | Volume de mails internes, SMB inhabituel | D5 → saut à 1:00 | Lumières orange |
| 2:35 | 9 Exfiltration | 200 Mo vers INTERNET-SIM | Volume sortant > 50 Mo | — | FAX de l'extrait |
| 2:50 | 10 Sauvegardes | Suppression des sauvegardes | Accès anormal à SRV-SAUVEGARDE | D6 | Rebondissement 4 ; indice 3 |
| 3:05 | 11 Impact | Chiffrement, comptes verrouillés | Corrélation d'impact (FIM) | D7 | Rançon, lumières rouges |
| 3:15 | 12 Reprise | — | Retour à la normale | D8 | Lumières vertes si réussite |
| 3:25 | Démasquage | — | Corrélation des indices | D9 | Rebondissement 6 |

Aucune étape jouable n'est sans détection : seule l'étape 1 n'a qu'une détection « info », c'est voulu (l'OSINT est invisible dans un vrai SI).

## 2. Déclencheur, effet et décision par phase

| Phase | Déclencheur | Effet (salle et jeu) | Décision des joueurs | Conséquence |
|---|---|---|---|---|
| 1 — Accès initial et détection (actes 1–2) | Le game master lance l'horloge à 3:00:00 | FAX de revendication, premières alertes | Qualifier vite et bloquer le phishing, sans croire la piste du prestataire | Détection rapide : +5 min par alerte · accès non vu en 5 min : saut à 2:00 |
| 2 — Compromission et escalade (acte 3) | Fin de la pause | Message vocal, alertes mail et logs | Isoler le compte **avant** la latéralisation, rétablir la journalisation | Réussite : pas de saut · échec : saut à 1:00 et FAX de l'exfiltration |
| 3 — Révélation et impact (acte 4 + démasquage) | Attaque des sauvegardes | Alarme, horloge qui tombe, indices des traîtres | Protéger la copie hors ligne, restaurer en 10 min, accuser avec preuve | Victoire des SOC, du Red ou des traîtres (arbre de décision § 4) |
