# Fiche technique des déclencheurs — services CWR et ghost agents

> Issue #27. Complète `infra/mapping_phases_services.md` (topics MQTT) : pour chaque service, **ce qui entre** (le message qui le déclenche), **ce qui sort** (l'effet et l'accusé de réception) et **ce qui se passe si le service tombe**.

## 1. Services de la salle

| Service | Entrée (topic MQTT) | Sortie attendue | Accusé (topic de retour) | Si le service ne répond pas |
|---|---|---|---|---|
| Horloge | `nao/clock/start · pause · stop · set · add` | Compte à rebours affiché sur l'écran principal | `nao/clock/state` toutes les 5 s (`{"remaining_s": …, "running": true}`) | La white team garde un chronomètre papier et annonce les paliers à voix haute |
| Écrans | `nao/screen/scene` | Changement de scène (accueil, Kibana, manifeste, rançon, victoire) | `nao/screen/ack` | Bascule manuelle depuis le PC de régie |
| Audio | `nao/audio/play · stop` | Piste jouée en local | `nao/audio/ack` | Lecture manuelle sur le PC de régie |
| Téléphone | `nao/phone/ring` | Sonnerie puis message vocal de Naoriste | `nao/phone/ack` | Un membre de l'équipe lit le message au téléphone |
| FAX | `nao/fax/print` | Impression du document (fichier local) | `nao/fax/ack` | Document papier déjà imprimé, posé par la white team |
| Lumières | `nao/lights` | Couleur d'ambiance | `nao/lights/ack` | Lumières laissées normales ; l'écran affiche la couleur |
| Chatbot | `nao/chatbot/mode` | Mode `off`, `naoriste` ou `naoriste_public` | `nao/chatbot/ack` | Réponses de secours imprimées (8 refus) |
| Signal Blue | `nao/blue/event` (publié par la white team) | Ajustement de l'horloge (+5 min) ou fin du RTO | `nao/clock/state` | La white team ajuste l'horloge à la main |

**Règle commune** : chaque service doit répondre en moins de **2 s**. Sans accusé au bout de 5 s, la régie passe en mode manuel pour ce service (colonne de droite) sans arrêter la partie.

## 2. Ghost agents (continuité du bruit de fond)

| Agent | Machine | Activité normale (boucle) | Rôle dans le scénario | Continuité |
|---|---|---|---|---|
| Julien Perrin | PC-EMP-01 | Ouvre ses mails toutes les 10 min, lit des fichiers du partage | **Clique sur le mail piégé et saisit ses identifiants** (étape 3, déclenché par la white team) | Si le poste est isolé par le SOC B, l'agent s'arrête : c'est voulu |
| Marie Lefèvre | PC-EMP-02 | Mails, consultation du partage | Cible du mail interne piégé (étape 8) | Continue pendant toute la partie |
| Camille Roussel | GHOSTS → SRV-FICHIERS | Ouvre `Dossier_Benoit.txt` toutes les 5 min (prototype de Tony) | Bruit de fond sur le partage | Redémarre automatiquement (service systemd) |
| Direction (Laurent Marchand) | GHOSTS → SRV-MAIL | Envoie 1 mail interne par heure | Identité usurpée par le phishing | Continue |

- Les agents démarrent **avant** le brief, pour que Kibana montre déjà de l'activité normale à 0:00.
- Le clic phishing n'est **jamais** automatique : il est déclenché par la white team (`nao/ghost/phish_click`) au moment prévu, pour que le Red ne dépende pas d'un hasard.
- Après un rollback, les agents repartent avec le snapshot « état initial ».
