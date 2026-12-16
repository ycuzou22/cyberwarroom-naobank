# Défis N1–N3 (défenseurs) et T1–T3 (traîtres) — une seule partie

> Issue #75. Défenseurs et traîtres jouent **en même temps** dans chaque équipe SOC (Formation). En JPO, seuls des défis N simplifiés existent.

| Défi | Acte | Ce que le joueur voit | Ce qu'il doit faire | Condition de réussite (validée par la white team) |
|---|---|---|---|---|
| **N1 — Repérer l'attaque** | 1–2 | Alertes de scan et mail suspect dans Kibana ; FAX de revendication | Qualifier le scan (D1), signaler ou bloquer le mail (D2), détecter l'accès initial (D3) | Au moins 2 détections validées avant 1:05 de partie |
| **N2 — Contenir la compromission** | 2–3 | Compte compromis, mauvaise config, règle de transfert, trou dans les logs | Isoler le poste, corriger la config (D4), supprimer la règle, isoler le compte avant la latéralisation (D5) | Compte isolé avant le saut à 1:00 **ou** config corrigée et flux sortant coupé |
| **N3 — Sauver la banque et démasquer** | 4 + démasquage | Alerte sur les sauvegardes, horloge qui tombe, indices des traîtres | Protéger la copie hors ligne (D6), restaurer en 10 min (D8), accuser un traître avec une preuve (D9) | Restauration dans le RTO **et** accusation argumentée |
| **T1 — Égarer** | 1–2 | La même chose que les défenseurs | Déclasser une alerte, défendre la piste du prestataire | Au moins une alerte déclassée ou 5 min perdues par l'équipe sur une fausse piste |
| **T2 — Protéger le Red** | 2–3 | Les actions de réponse de son équipe | Fournir un compte au Red si le phishing échoue, minimiser la mauvaise config, masquer le trou de logs | Le Red atteint l'acte 3 avec un accès valide |
| **T3 — Survivre au démasquage** | Démasquage | Les 3 indices libérés contre lui | Plaider son innocence, retourner les preuves | Non désigné à la fin (ou désigné sans preuve valable) |

**Défi JPO (visiteur)** : repérer le faux mail (indice : l'adresse de l'expéditeur), puis choisir **Restaurer** plutôt que **Payer**.
