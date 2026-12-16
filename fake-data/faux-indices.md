# Faux indices et vrai indice — un par rebondissement

> Issue #67. Un document ou un mail par rebondissement de `narratif/rebondissements.md`, plus **le vrai indice** qui mène aux traîtres. Fictif.

| Rebondissement | Document ou mail | Contenu | Vrai ou faux ? | Ce qui le trahit |
|---|---|---|---|---|
| 1. Fausse alerte | Ticket de maintenance du pare-feu | « Mise à jour des règles jeudi 0:40 » | Faux : explique l'alerte à tort | Le ticket est daté d'une autre semaine |
| 2. Le prestataire | Mail « Intervention prévue » signé du prestataire | Annonce une intervention à distance | Faux : écrit par le Red | Envoyé depuis le VLAN 99, aucun ticket (note interne, règle 3) |
| 3. Compte compromis | Journal de connexion de Julien Perrin | Connexion à 0:52 pendant le comité de crédit | Vrai | Julien est en réunion selon le planning |
| 4. Sauvegardes | Copie de la procédure de sauvegarde annotée | « Clé SSH sur SRV-FICHIERS » entourée | Vrai | Montre le chemin du Red vers les sauvegardes |
| 5. Communication suspecte | Message chiffré « Tout est prêt pour jeudi » | Message d'un compte SOC vers une adresse externe | **Vrai indice** des traîtres | Envoyé depuis le compte du joueur traître à l'heure d'une alerte déclassée |
| 6. Révélation | Export des alertes fermées | Les alertes déclassées portent le même identifiant d'analyste | **Vrai indice** | Recoupe le message n° 5 |

Les indices 5 et 6 ne portent **jamais** de vrai nom : l'identifiant d'analyste est celui attribué au joueur pour la partie (ex. `analyste-A3`).
