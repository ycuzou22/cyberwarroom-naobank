# Contexte — Nao Bank et Naoriste

> Issue #73. Fiche de référence pour tous les pôles. Tout est **fictif**.

## Nao Bank (la cible)

- **Quoi** : néobanque fictive, siège à Nantes, environ 1 200 collaborateurs et 350 000 clients.
- **Ce qu'elle met en avant** : « la banque de confiance, 100 % en ligne ».
- **Son point faible** : une croissance rapide, une sécurité qui a suivi de loin. Le SOC est jeune et compte des stagiaires ; les sauvegardes sont faites mais rarement testées.
- **Ce qui est en jeu** : la disponibilité de la banque en ligne, les données des clients, la réputation.
- **Personnes clés** (fictives) : Laurent Marchand (direction générale), Sophie Delmas (risques), Nicolas Favre (DSI), Élodie Garnier (conformité), Julien Perrin et Marie Lefèvre (conseillers). Fiches complètes : `fake-data/employes.md`.

## Naoriste (l'attaquant)

- **Quoi** : collectif hacktiviste fictif. Il reproche à Nao Bank de vendre une « confiance » qu'elle ne garantit pas.
- **Motivation** : **idéologique**. Naoriste veut humilier la banque publiquement, pas s'enrichir.
- **Règle d'or** : **pas de rançon négociable**. Le chatbot de Naoriste refuse toute discussion et ne donne jamais de montant. Payer ne sert à rien.
- **Méthode** : préparation (OSINT), hameçonnage, installation discrète, puis impact visible (fuite, chiffrement, indisponibilité).
- **Complicité interne** : en Formation, un traître par équipe SOC, désigné en secret parmi les joueurs (aucun vrai nom).
- **Ton** : froid, sûr de lui, jamais insultant, jamais violent.

## Message à retenir

- **Formation** : détecter tôt, contenir vite, toujours protéger une copie de sauvegarde hors ligne, se méfier des explications trop commodes.
- **JPO** : « On ne négocie pas, on sauvegarde. »
