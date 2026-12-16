# Placement des failles — machine / faille / étape

> Issue #37. Chaque faille est **volontaire, documentée et réversible par snapshot**. Elle n'existe que dans le labo isolé. Numérotation des étapes : cahier des charges v2 (§ 3.2).

| Étape | Machine | Faille volontaire | Comment le Red l'exploite | Comment le SOC la voit | Correction attendue (SOC B) | Remise à zéro |
|---|---|---|---|---|---|---|
| 1 OSINT | DMZ-WEB | Page « Équipe » du site public avec noms, postes et format des adresses (`prenom.nom@naobank.fr`) ; « fuite » d'un ancien organigramme | Construit la liste des cibles | Consultations répétées du site (logs web) | — (information publique) | Snapshot DMZ-WEB |
| 2a Scan externe | DMZ-WEB | Services inutiles ouverts (FTP 21 en plus du web) | Nmap sur la DMZ | Règle « scan de ports » sur pfSense | Fermer le service inutile | Snapshot |
| 3 Phishing | SRV-MAIL | Pas de filtrage SPF/DMARC sur le port 25 entrant depuis VLAN 99 | Envoie un mail usurpant Laurent Marchand | Mail avec lien externe, clic du ghost agent | Bloquer l'expéditeur, purger le mail | Snapshot SRV-MAIL |
| 4 Accès initial | PC-EMP-01 | Utilisateur Julien Perrin administrateur local, exécution de scripts PowerShell autorisée | Lance un script depuis le dossier Téléchargements | Processus PowerShell suspect (Elastic Agent) | Isoler le poste, réinitialiser le mot de passe | Snapshot PC-EMP-01 |
| 2b Scan interne | Réseau | Règle pfSense PROD → SRV-FICHIERS 22 trop large (ligne 9 de la matrice des flux) | Découvre SSH ouvert | Connexions vers de nombreux ports internes | Restreindre la règle pfSense | Restauration de la config pfSense |
| **5 Mauvaise config** | **SRV-FICHIERS** | **SSH joignable depuis PROD + compte de service `svc-scan` au mot de passe faible présent dans un document du partage + `sudo` sans mot de passe sur `tar`** | Se connecte en `svc-scan`, élève ses privilèges via `sudo tar` | Connexion SSH depuis PROD, commande sudo inhabituelle | Retirer la règle sudo, changer le mot de passe, fermer le port 22 côté PROD | Snapshot SRV-FICHIERS |
| 6 Persistance | SRV-MAIL (webmail) | Les utilisateurs peuvent créer des règles de transfert vers l'extérieur | Règle de transfert vers une adresse d'INTERNET-SIM | Log « nouvelle règle de transfert » | Supprimer la règle, bloquer le transfert externe | Snapshot SRV-MAIL |
| 7 Évasion | PC-EMP-01 | L'utilisateur administrateur local peut arrêter le service Elastic Agent | Arrête l'agent | Agent silencieux dans Fleet | Redémarrer l'agent, retirer les droits admin | Snapshot |
| 8 Latéralisation | SRV-FICHIERS | Partage `Direction` lisible par tous les utilisateurs du domaine | Accès SMB avec le compte volé | Accès SMB inhabituel | Corriger les droits du partage | Snapshot |
| 9 Exfiltration | pfSense | Sortie PROD → INTERNET-SIM 443 non filtrée en volume | Copie 200 Mo | Volume sortant anormal | Couper le flux | Config pfSense |
| 10 Sauvegardes | SRV-SAUVEGARDE | Clé SSH de sauvegarde lisible sur SRV-FICHIERS (accès root obtenu à l'étape 5) | Supprime les sauvegardes en ligne | Suppression de fichiers de sauvegarde | Protéger la **copie hors ligne** (non montée) | Snapshot |
| 11 Impact | SRV-FICHIERS | Partage de test chiffrable | Script de chiffrement sur des fichiers factices ; wiper et DDoS simulés | FIM, alertes en rafale | Plan de reprise | Snapshot « état initial » |

**Règle** : aucune faille n'est exploitable depuis un autre réseau que ceux du labo. Le snapshot « état initial » remet toutes les failles en place avant chaque partie (rollback ≤ 15 min, mesure à faire en séance 4).
