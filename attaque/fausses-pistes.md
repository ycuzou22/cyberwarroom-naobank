# Fausses pistes côté attaque

> Issue #107. Cinq fausses pistes que le Red laisse volontairement pour égarer les SOC, chacune avec l'**indice** qui permet de la démasquer. Elles occupent les SOC sans bloquer la partie.

| # | Acte | Fausse piste laissée par le Red | Ce que le SOC croit | Indice qui la démasque | Où le trouver |
|---|---|---|---|---|---|
| 1 | 1 | Scan lancé depuis une 2e adresse du VLAN 99 juste après le vrai | Deux attaquants différents | Même empreinte Nmap (mêmes ports, même ordre) | Logs pfSense |
| 2 | 1 | Mail piégé signé au nom du « prestataire informatique » | Le prestataire est compromis | L'en-tête `Received` montre un envoi depuis le VLAN 99, pas du domaine du prestataire | En-têtes du mail sur SRV-MAIL |
| 3 | 2 | Fichier `outil_maintenance.exe` déposé sur PC-EMP-02 (jamais exécuté) | Le poste 02 est compromis | Aucun processus lancé ; horodatage postérieur à l'accès sur PC-EMP-01 | Elastic Agent de PC-EMP-02 |
| 4 | 3 | Connexion SSH ratée vers SRV-SAUVEGARDE depuis PC-EMP-02 | Attaque directe des sauvegardes | Le vrai accès aux sauvegardes viendra de SRV-FICHIERS (clé SSH) | Logs SSH de SRV-SAUVEGARDE |
| 5 | 3 | Note `rancon.txt` au nom d'un « autre groupe » sur le partage | Deux groupes attaquent Nao Bank | Le texte reprend mot pour mot la revendication de Naoriste | Partage de fichiers + FAX de l'acte 1 |

Règle : une fausse piste ne doit jamais coûter plus de 10 min au SOC ; la white team peut libérer l'indice si les SOC s'enlisent.
