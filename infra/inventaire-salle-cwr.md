# Inventaire de la salle CWR — à remplir sur place

> Mission de Yamao (M11), échéance **vendredi 18 décembre**. À faire dans la salle, avec Alexandre ou Adrian si possible.
> But : savoir si le plan de la séance 4 (`docs/grille-seance-4.md`) et le cahier des charges v2 (`docs/cahier-des-charges-v2.md`, § 2) tiennent physiquement.
> Règle : **aucun identifiant réel** dans ce fichier (pas de numéro de série, d'adresse MAC, d'IP publique ni de mot de passe). Des noms génériques suffisent.

Statut : **OK** (présent et fonctionne) · **KO** (présent mais en panne) · **Absent** · **?** (non vérifié)

## 1. Services de la salle (pilotés par le scénario)

| Équipement | Statut | Combien | Branché comment (filaire, Wi-Fi CWR, USB, HDMI…) | Pilotable par le réseau ? (MQTT, HTTP, autre) | Remarque |
| --- | --- | --- | --- | --- | --- |
| Horloge digitale (compte à rebours) | ? | | | | Doit afficher 3:00:00 (Formation) et 10:00 (JPO), se figer, sauter de palier |
| Écrans de la salle (manifeste vidéo) | ? | | | | Lecture vidéo en local, pas en streaming |
| Téléphone (message vocal de Naoriste) | ? | | | | |
| FAX ou imprimante (note + extrait exfiltré) | ? | | | | |
| Lumières (normale, tamisée, rouge, verte) | ? | | | | |
| Poste du chatbot de Naoriste | ? | | | | |
| Haut-parleurs / ambiance sonore | ? | | | | |

## 2. Réseau

| Élément | Statut | Détail à relever | Remarque |
| --- | --- | --- | --- |
| Borne Wi-Fi | ? | Modèle générique, normes (Wi-Fi 5 / 6), nombre de réseaux possibles | Peut-elle créer un 3e réseau « CWR-Red » ? |
| Réseau CWR (équipe, régie) | ? | VLAN associé | |
| Réseau CWR-Player (joueurs) | ? | VLAN associé | |
| Liaison réseau Wi-Fi → VLAN | ? | La borne sait-elle relier chaque réseau à un VLAN (802.1Q) ? | Indispensable pour isoler le Red |
| Switch | ? | Administrable ? 802.1Q ? Nombre de ports libres | Il faut : 1 port vers le serveur + 4 ports Red + 1 port régie (minimum) |
| Baies de brassage | ? | Ports utilisables (15 et 25 annoncés) | |
| Routeur 5G | ? | Peut-on couper l'accès des joueurs pendant le jeu ? | |
| Carte réseau du serveur | ? | Vitesse relevée avec `ethtool` (1 ou 2,5 Gbit/s) | À relever par Adrian |

## 3. Postes et places

| Élément | Statut | Combien | Remarque |
| --- | --- | --- | --- |
| PC disponibles pour les joueurs SOC | ? | | Il en faut 8 (SOC A + SOC B) |
| PC disponibles pour le Red | ? | | 4 joueurs ; Kali en clé USB ou VM locale possible ? |
| Clés USB bootables Kali | ? | | |
| Poste de régie (white team) | ? | | Doit piloter l'horloge et les services |
| Places assises dans la zone SOC | ? | | |
| Zone séparée pour le Red | ? | | Salle annexe ou coin isolé, sans vue sur les écrans du SOC |
| Prises électriques et multiprises | ? | | |

## 4. Conclusion de l'inventaire

- Ce qui manque pour la séance 4 (6 janvier) :
- Ce qui manque pour une Formation complète (12 apprenants) :
- Ce qui manque pour la JPO :
- Décisions à prendre (Wi-Fi Red, achat, prêt de matériel) :

Inventaire réalisé le ______ par ______.
