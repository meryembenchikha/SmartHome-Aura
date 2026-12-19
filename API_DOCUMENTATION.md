# API Documentation

Base URL: `http://127.0.0.1:5000/api`

| Méthode | Route | Description |
|---|---|---|
| GET | `/health` | Vérifier le serveur |
| GET | `/state` | Lire contexte, paramètres et climatiseur |
| POST | `/sensors` | Mettre à jour les capteurs |
| POST | `/evaluate` | Exécuter raisonnement et décision |
| POST | `/settings` | Modifier les paramètres |
| GET | `/arrivals` | Lister les heures de retour observées |
| POST | `/arrivals` | Ajouter une heure de retour observée |
| GET | `/history` | Consulter les décisions |
| POST | `/manual` | Commander l'actionneur simulé |
| POST | `/reset` | Réinitialiser la simulation |

## Exemple POST /sensors
```json
{
  "indoor_temperature": 30,
  "outdoor_temperature": 35,
  "presence": false,
  "window_open": false,
  "simulation_time": "17:00",
  "expected_arrival": "18:00"
}
```

## Exemple POST /evaluate
Réponse : contexte interprété, résultats du raisonnement, règle sélectionnée et résultat de l'action simulée.
