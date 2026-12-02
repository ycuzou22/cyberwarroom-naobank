# Mapping phases → services physiques

Mapping entre les phases du scénario Nao Bank (CyberWarRoom) et les services physiques déclenchés : horloge, écrans, audio, FAX, lumières et chatbot.

> **Hypothèse** : bus d'événements de type MQTT, avec un topic par service. Si la stack est différente (WebSocket, HTTP, GPIO direct), seul le format du signal change, pas le mapping.

## 1. Phases et services déclenchés

| Mode | Phase | Horloge | Écrans | Audio | FAX | Lumières | Chatbot |
|---|---|---|---|---|---|---|---|
| Commun | Lancement | Heure normale (pas de compte à rebours) | Écran d'accueil Nao Bank | Ambiance SOC discrète | Veille | – | Désactivé |
| Normal | D1 – Premiers signes | – | Journaux de connexions inhabituelles, fiche Naoristes | Ambiance + bip d'alerte légère | Revendication des Naoristes | – | Actif : assistant SOC neutre |
| Normal | D2 – Compromission | – | Alertes SIEM, comptes suspects | Alerte moyenne | – | – | Répond sur les logs et le SIEM |
| Normal | D3 – Sauvegardes | Compte à rebours | Alerte critique serveur de sauvegarde | Alarme critique + boucle d'urgence | – | – | Aide à la coordination, répond sous pression |
| Traître | D1 – Mauvaise piste | – | Alertes + dossiers employés/prestataires | Ambiance + bip d'alerte | – | – | Mode taupe : oriente vers le prestataire externe |
| Traître | D2 – Incohérences | – | Journaux de connexion et rapports SOC (avec contradictions) | Alerte moyenne | – | – | Minimise les alertes, détourne l'attention |
| Traître | D3 – Démasquer la taupe | Optionnel : compte à rebours d'accusation | Communications, logs, éléments sur l'équipe | Musique de tension | Communication fictive avec un Naoriste (indice clé) | – | Défend sa position : « les preuves sont mal interprétées » |
| Commun | Fin victoire | Arrêt du compte à rebours | Écran de victoire | Jingle de fin | Rapport final (option) | 🟢 Lumières vertes | Désactivé |
| Commun | Fin échec | Arrêt du compte à rebours | Écran d'échec | Jingle de fin | Rapport final (option) | 🔴 Lumières rouges | Désactivé |

## 2. Signaux techniques par service

| Service | Topic (déclencheur) | Payload (exemple) | Effet attendu |
|---|---|---|---|
| Horloge | `nao/clock/start` · `nao/clock/stop` · `nao/clock/reset` | `{"duration_s": 600}` | Lance, arrête ou remet à zéro le compte à rebours |
| Écrans | `nao/screen/scene` | `{"screen": "A", "scene": "siem_alerts"}` | Change la scène affichée (une scène par phase) |
| Audio | `nao/audio/play` · `nao/audio/stop` | `{"track": "alarm_critical", "loop": true, "volume": 0.8}` | Joue ou coupe une piste |
| FAX | `nao/fax/print` | `{"doc": "claim_naoristes"}` | Imprime le document correspondant (un fichier par doc) |
| Chatbot | `nao/chatbot/mode` | `{"mode": "off \| soc \| traitor"}` | Change le prompt système ou le comportement |
| Lumière | `nao/lumiere` | `{"lumieres": "red"}` ou `{"lumieres": "green"}` | Fin de scénario : vert si victoire, rouge si échec |
| Global (phase) | `nao/phase` | `{"mode": "normal\|traitor", "phase": 0\|1\|2\|3\|"end"}` | Signal global : chaque service s'abonne et réagit selon sa ligne du tableau 1 (ou un orchestrateur le traduit en signaux individuels) |

## 3. Règles de cohérence

- **Aucun effet avant sa phase** : le compte à rebours ne démarre qu'à l'entrée en Normal D3, et le FAX « communication Naoriste » n'est imprimé qu'en Traître D3.
- **Le chatbot change de mode au bon moment** : en mode traître, il passe de `soc` à `traitor` dès Traître D1.
- **Les indices ne sont pas donnés trop tôt** : la communication avec le Naoriste n'apparaît qu'en Traître D3.
- **Les lumières ne changent qu'en fin de scénario** : vert si victoire, rouge si échec.