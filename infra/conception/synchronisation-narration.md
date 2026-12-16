# Synchronisation narration / déclenchement

> Issue #40. Pour chaque message de la partie : **qui le publie** (white team ou automatique) et **quel garde-fou** empêche qu'il parte au mauvais moment.

| Moment | Message narratif | Publié par | Topic | Garde-fou |
|---|---|---|---|---|
| Brief | Écran d'accueil, enveloppes secrètes | White team | `nao/phase {act:0}` | Horloge figée tant que le game master n'a pas lancé |
| Acte 1 | Revendication de Naoriste (FAX) | White team | `nao/fax/print claim_naoriste` | Une seule impression par partie (drapeau `sent` dans le moteur) |
| Acte 2, D3 | Manifeste vidéo | White team, après constat | `nao/screen/scene manifesto` | Refusé si `act < 2` |
| Acte 2 | Indice 1 des traîtres | White team | (papier ou écran SOC) | Jamais avant 1:05 de partie |
| Pause | Écran pause | Automatique (horloge en pause) | `nao/clock/pause` | Reprise uniquement par le game master |
| Acte 3 | Message vocal de Naoriste | White team | `nao/phone/ring` | Refusé si `act < 3` |
| Acte 3, D5 | Saut à 1:00 | White team | `nao/clock/set 3600` | Refusé si l'horloge affiche déjà moins de 1:00 |
| Acte 3 | FAX de l'exfiltration | White team | `nao/fax/print extrait_exfiltre` | Refusé si l'étape 9 n'est pas validée |
| Acte 4 | Écran rançon, lumières rouges | **Automatique** quand l'horloge atteint 0 | `nao/screen/scene ransom` | Annulable par la white team en cas d'erreur |
| Reprise | Lumières vertes | White team, après restauration constatée | `nao/blue/event restore_done` | Refusé avant l'étape 11 |

**Principes**
1. Un seul message automatique : la fin de l'horloge. Tout le reste passe par la white team, pour que la narration suive le jeu réel.
2. Le moteur CWR refuse tout message dont l'acte est antérieur à l'acte courant (`nao/phase`).
3. Chaque message publié est journalisé (heure, auteur) pour le débrief.
4. En JPO, la régie déclenche tout depuis 5 boutons (Accueil, Accès, Pression, Payer, Restaurer).
