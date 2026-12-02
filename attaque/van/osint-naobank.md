# Tâche 1 : Liste des 10 informations OSINT

| N° | Information publique fictive | Utilité pour les attaquants |
|---:|---|---|
| 1 | Nom du DSI : Nicolas Favre, sur LinkedIn. | Identifier le responsable informatique et une personne importante à cibler. |
| 2 | Format des adresses mail : prenom.nom@naobank.fr. | Déduire les adresses mail des employés. |
| 3 | Offre d'emploi mentionnant Microsoft 365. | Identifier les outils utilisés par la banque. |
| 4 | Offre d'emploi mentionnant l'administration de serveurs Linux. | Identifier le système d'exploitation utilisé par certains serveurs de la banque. |
| 5 | Publication LinkedIn présentant les activités. | Identifier les activités de la banque. |
| 6 | Site officiel : naobank.fr. | Identifier les pages publiques et les services de la banque. |
| 7 | Organigramme fictif de Nao Bank établi à partir de la liste des employés. | Identifier les responsables, les différents services et les liens hiérarchiques. |
| 8 | Informations fictives faisant suspecter un prestataire informatique externe. | Orienter les investigations vers une possible origine externe de l'attaque. |
| 9 | Annonce de recrutement d'un administrateur réseau. | Identifier les compétences et technologies recherchées. |
| 10 | Coordonnées du service client publiées sur le site officiel de Nao Bank. | Identifier les moyens de contact utilisés par les clients et les services de communication de la banque. |

## Présentation du travail OSINT

J'ai préparé 10 informations fictives accessibles publiquement sur Nao Bank. Pour chacune, j'ai indiqué comment un attaquant pourrait utiliser cette information pour préparer son attaque.

Ces informations servent à alimenter notre scénario OSINT.

# Tâche 2 : Écrire le mail de phishing

## Scénario

Une notification urgente concernant le compte Microsoft 365 d'un employé.

## Mail fictif

**EXPÉDITEUR :** support-it@nаobаnk.fr

**OBJET :** URGENT - Expiration de votre compte Microsoft 365

Bonjour,

Le service informatique de Nao Bank vous informe que votre session Microsoft 365 nécessite une vérification.

Une intervention est prévue aujourd'hui afin d'éviter toute interruption de votre accès professionnel.

Merci de prendre connaissance de cette notification et de suivre la procédure indiquée dans notre simulation.

Cordialement,

Service informatique  
Nao Bank

**Template HTML modifiable :** [Consulter le template](./template-phishing.html)
**Template de phishing :** https://naobank-support.example/template-phishing

## Les 3 indices qui montrent que le mail est faux

| N° | Indice | Explication |
|---|---|---|
| 1 | Caractère inhabituel | Le « a » dans l'adresse de l'expéditeur utilise un caractère cyrillique à la place du « a » latin. |
| 2 | Urgence artificielle | Le message insiste sur une intervention immédiate pour pousser l'employé à agir rapidement. |
| 3 | Procédure suspecte | Le message réclame une vérification du compte sans préciser clairement la procédure officielle à suivre. |