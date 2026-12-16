# Tâche 2 – Description détaillée des personnages

## 1. La taupe (rôle secret, joueur désigné à chaque partie)

### Identité
La taupe est un analyste SOC stagiaire de Nao Bank. Ce rôle est confié en secret à un joueur du SOC à chaque partie : la fiche ne porte aucun nom réel. Il travaille au sein de l'équipe chargée de surveiller les événements de sécurité et de détecter les activités suspectes.

Cependant, il entretient secrètement des relations avec les Naoristes et leur transmet certaines informations internes de la banque.

### Personnalité
- Discret : il évite d'attirer l'attention sur ses activités.
- Manipulateur : il cherche à influencer les décisions des autres participants.
- Calculateur : il intervient au moment opportun pour détourner les soupçons.
- Opportuniste : il profite des incertitudes de l'enquête pour protéger son identité.

### Objectifs
- Transmettre des informations internes aux Naoristes.
- Ralentir les investigations du SOC.
- Orienter les participants vers de fausses pistes.
- Éviter d'être identifié comme responsable de la fuite d'informations.

### Interventions dans le scénario
- **Phase 1 :** orienter les soupçons vers un prestataire externe.
- **Phase 2 :** minimiser certaines alertes et semer le doute sur les événements détectés.
- **Phase 3 :** tenter de dissimuler les éléments qui permettent de révéler son implication.

Répliques prêtes à l'emploi pour le joueur désigné :

- **Phase 1** : « Ces connexions pourraient provenir de notre prestataire informatique. » · « Je pense qu'il est trop tôt pour accuser quelqu'un en interne. » · « Concentrons-nous plutôt sur les activités provenant de l'extérieur. »
- **Phase 2** : « Cette alerte ressemble à une erreur de configuration. » · « Nous risquons de perdre du temps en analysant cette piste. » · « Je ne pense pas que le compte soit réellement compromis. »
- **Phase 3** : « Vous faites fausse route, ces éléments ne prouvent rien. » · « Quelqu'un cherche simplement à me faire porter la responsabilité. » · « Vous devriez vérifier vos sources avant de m'accuser. »

*Ces interventions sont jouées par le joueur SOC désigné traître, pendant la même partie que les défenseurs (Formation uniquement ; pas de taupe en JPO).*

---

## 2. Les Naoristes

### Identité
Les Naoristes sont un collectif fictif d'hacktivistes opposé à Nao Bank. Ils organisent une opération visant à compromettre le système d'information de la banque et à perturber ses services.

Ils disposent notamment d'une source interne : la taupe.

### Personnalité et comportement
- Provocateurs : ils cherchent à déstabiliser les équipes de sécurité.
- Déterminés : ils poursuivent leurs objectifs malgré les mesures de défense.
- Stratégiques : ils utilisent plusieurs méthodes pour atteindre leurs objectifs.
- Opportunistes : ils exploitent les faiblesses techniques et organisationnelles.

### Objectifs
- Compromettre le système d'information de Nao Bank.
- Perturber les services numériques.
- Prendre le contrôle de certains comptes.
- Tenter de détruire les sauvegardes.
- Exploiter les informations transmises par leur contact interne.

### Messages des Naoristes selon les phases

**Phase 1 – Reconnaissance**

« Nous connaissons votre système mieux que vous ne le pensez. Votre sécurité n'est qu'une illusion. »

**Phase 2 – Compromission**

« Vos défenses commencent à céder. Chaque minute qui passe nous rapproche de notre objectif. »

**Phase 3 – Menace finale**

« Vous avez peut-être identifié certaines de nos actions, mais il est déjà trop tard pour tout arrêter. »

---

## 3. Le chatbot

### Rôle
Le chatbot est l'interlocuteur automatisé associé aux échanges avec les Naoristes. Il répond aux tentatives de négociation et aux demandes des participants.

### Personnalité
- Froid : il ne manifeste aucune émotion.
- Automatique : il utilise des réponses prédéfinies.
- Inf l exible : il ne modifie jamais les conditions imposées.
- Impersonnel : aucun responsable humain n'est disponible pour intervenir.

### Règles de fonctionnement

Le chatbot suit une liste de réponses prédéfinies selon le type de demande du joueur.

| Rang | Quand le joueur… | Refus | Fin du message |
|---|---|---|---|
| 1 | Donne une réponse par défaut | Non. | Réponse automatique · Réf. |
| 2 | Propose un compromis | Il n'y a rien à négocier. | Réponse automatique · NB |
| 3 | Demande ce que veulent les Naoristes | Cette information n'est pas communiquée. | Réponse automatique · 2026 |
| 4 | Demande un délai ou l'arrêt du compte à rebours | Le compte à rebours ne sera pas modifié. | Réponse automatique · 0417 |
| 5 | Propose de payer | Aucune contrepartie ne sera acceptée. | Réponse automatique · voir |
| 6 | Demande un responsable | Aucun interlocuteur n'est disponible. | Réponse automatique · archive |
| 7 | Insiste ou se répète | Vous avez déjà reçu une réponse. Elle n'a pas changé. | Réponse automatique · de la |
| 8 | Fait un dernier échange (palier 0 min) | La discussion est close. | Réponse automatique · messagerie |

### Fonctionnement du chatbot
1. Le joueur envoie un message.
2. Le chatbot identifie le type de demande.
3. Il sélectionne la réponse correspondant au rang associé.
4. Il ajoute la fin de message prédéfinie.
5. Il ne négocie pas et ne modifie pas les conditions.
6. Au palier 0 minute, la discussion est définitivement close.

Les réponses sont fixes : le chatbot ne doit pas improviser ni proposer de nouvelles conditions.

---

## 4. Différences entre les deux modes de jeu

| Élément | Mode normal | Mode traître |
|---|---|---|
| Taupe | Absente en tant que traître actif | Présente et secrètement impliquée |
| Naoristes | Adversaires externes | Adversaires aidés par la taupe |
| Chatbot | Répond selon les règles prédéfinies | Répond selon les mêmes règles prédéfinies |
| Objectif des joueurs | Défendre Nao Bank | Défendre Nao Bank et identifier la taupe |

---

## 5. Résultat attendu

Cette description permet de définir les rôles, les personnalités et les interventions des différents personnages du scénario CyberWarRoom – Nao Bank.

Elle fournit également un fonctionnement précis du chatbot, avec huit situations de dialogue et leurs réponses prédéfinies, afin de garantir la cohérence des échanges pendant la simulation.