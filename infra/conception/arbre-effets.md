# Arbre technique des effets — état technique → effet en salle

> Issue #28. Cohérent avec `infra/mapping_phases_services.md` et `narratif/arbre-de-decision.md` (D1 à D9). Chaque effet est déclenché par la **white team** à partir d'un état technique constaté ; aucun effet n'est automatique côté joueurs.

```mermaid
flowchart TD
    T0["Partie lancée<br/>clock/start 10800 s"] --> T1{"Détection validée ?<br/>(D1, D3, D5...)"}
    T1 -- oui --> E1["nao/blue/event detection_validated<br/>horloge +5 min"]
    T1 -- non --> T2{"Accès initial tenu 5 min<br/>sans détection ? (D3)"}
    T2 -- oui --> E2["clock/set 7200 s<br/>écran : manifeste vidéo · lumières tamisées"]
    T2 -- non --> T3
    E2 --> T3{"Règle de transfert créée ?<br/>(étape 6)"}
    T3 -- oui --> E3["phone/ring naoriste_vocal_1"]
    T3 --> T4{"Latéralisation réussie ? (D5)"}
    T4 -- oui --> E4["clock/set 3600 s<br/>lumières orange · alarme"]
    T4 --> T5{"200 Mo exfiltrés ? (étape 9)"}
    T5 -- oui --> E5["fax/print extrait_exfiltre + manifeste"]
    T5 --> T6{"Horloge à 0 sans containment ? (D7)"}
    T6 -- oui --> E6["écran rançon · lumières rouges<br/>chatbot exige la rançon"]
    T6 -- non --> E7["écran incident contenu · lumières vertes"]
    E6 --> T7{"Restauration en ≤ 10 min ? (D8)"}
    T7 -- oui --> E7
    T7 -- non --> E8["écran échec · lumières rouges"]
```

| État technique (constaté par) | Effet en salle | Message |
|---|---|---|
| Détection qualifiée par le SOC (white team) | Horloge +5 min | `nao/blue/event` `detection_validated` |
| Session du Red active 5 min sur PC-EMP-01 sans alerte qualifiée (white team, Kibana) | Saut à 2:00, manifeste vidéo, lumières tamisées | `clock/set 7200`, `screen/scene manifesto`, `lights dim` |
| Règle de transfert visible dans les logs du serveur mail | Message vocal de Naoriste | `phone/ring` |
| Accès SMB au partage `Direction` avec le compte volé | Saut à 1:00, lumières orange, alarme | `clock/set 3600`, `lights orange`, `audio/play alarm` |
| Volume sortant ≥ 200 Mo vers INTERNET-SIM | FAX de l'extrait exfiltré | `fax/print extrait_exfiltre` |
| Horloge à 0, aucun containment validé | Écran rançon, lumières rouges, chatbot en mode rançon | `screen/scene ransom`, `lights red`, `chatbot/mode naoriste` |
| Sauvegarde restaurée et services joignables (white team) | Lumières vertes, horloge arrêtée | `blue/event restore_done`, `lights green`, `clock/stop` |
