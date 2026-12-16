# Procédure de sauvegarde et de restauration — Nao Bank (document fictif)

**Propriétaire :** Nicolas Favre (DSI) · **Objectif de reprise (RTO) :** 10 minutes

## Sauvegarde
1. Chaque nuit, SRV-SAUVEGARDE copie les partages de SRV-FICHIERS et les boîtes de SRV-MAIL.
2. Une **copie hors ligne** est faite chaque semaine sur un disque qui n'est pas monté en dehors de la copie.
3. Le compte technique utilise une clé SSH stockée sur SRV-FICHIERS. *(Faiblesse connue, voir étape 10.)*

## Restauration (à suivre par le SOC B)
1. Isoler la machine touchée.
2. Vérifier que la copie hors ligne n'a pas été modifiée (date et empreinte).
3. Monter la copie hors ligne sur SRV-SAUVEGARDE.
4. Restaurer le partage touché.
5. Vérifier l'accès au partage depuis PC-EMP-02.
6. Démonter la copie hors ligne et prévenir la white team (`restore_done`).
