# Faux employés de Nao Bank

> Issue #63. 100 % fictif. Noms repris des mails déjà présents dans `fake-data/mails/` et de la kill chain. À rapprocher des profils de Tony (#97) : en cas d'écart, ce fichier sert de base et Tony ajoute la journée type.

| Nom | Poste | Adresse | Trait de caractère | Rôle dans le scénario |
|---|---|---|---|---|
| Laurent Marchand | Directeur général | laurent.marchand@naobank.fr | Pressé, signe ses mails « LM » | Identité usurpée par le phishing (étape 3) |
| Nicolas Favre | DSI | nicolas.favre@naobank.fr | Méfiant envers les prestataires | Cité par la piste du prestataire |
| Sophie Delmas | Responsable des risques | sophie.delmas@naobank.fr | Rigoureuse, planifie tout | Reçoit l'alerte sur les sauvegardes |
| Élodie Garnier | Responsable conformité | elodie.garnier@naobank.fr | Vigilante, signale les mails douteux | Reçoit un mail de test et peut le signaler |
| Antoine Girard | Contrôleur de gestion | antoine.girard@naobank.fr | Travaille en fin de mois sous pression | Bruit de fond (mails comptables) |
| Claire Besson | Juriste | claire.besson@naobank.fr | Relit tout deux fois | Bruit de fond (contrats) |
| Julien Perrin | Conseiller crédit | julien.perrin@naobank.fr | Clique vite, administrateur local de son poste | **Première victime** (PC-EMP-01) |
| Marie Lefèvre | Assistante de direction | marie.lefevre@naobank.fr | Serviable, organise les salles | Cible du mail interne piégé (étape 8, PC-EMP-02) |
| Camille Roussel | Chargée de clientèle | camille.roussel@naobank.fr | Ouvre souvent les mêmes dossiers | Ghost agent sur le partage (`Dossier_Benoit.txt`) |
| Thomas Leroy | Chargé d'affaires entreprises | thomas.leroy@naobank.fr | Toujours en rendez-vous | Bruit de fond |

Les comptes et mots de passe de jeu sont générés au déploiement et rangés dans le vault Ansible : aucun mot de passe dans ce fichier.
