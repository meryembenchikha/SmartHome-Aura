# SmartHome-Aura

Prototype Web de gestion adaptative de la climatisation dans une maison connectée, basé sur une architecture **inspirée** des principes du middleware Aura.

## Prérequis
- Windows 10/11
- Python 3.11 ou supérieur (cocher `Add Python to PATH`)
- Connexion Internet uniquement lors de l'installation des dépendances Python. Les polices Google sont facultatives.

## Installation et lancement
1. Extraire `SmartHome-Aura.zip`.
2. Double-cliquer sur `install.bat` (première utilisation).
3. Double-cliquer sur `start.bat`.
4. Ouvrir http://127.0.0.1:5000 si le navigateur ne s'ouvre pas.
5. Pour arrêter le serveur : `stop.bat`.

Le frontend est servi directement par Flask : Node.js n'est pas nécessaire.

## Fonctionnalités
- Dashboard de contexte et état du climatiseur simulé.
- Capteurs simulés : températures, présence, fenêtre, horloge de simulation.
- Moteur de raisonnement et règles de décision explicables.
- Anticipation du retour utilisateur.
- Apprentissage de l'heure de retour par moyenne mobile exponentielle (EMA).
- Historique persistant des décisions dans SQLite.
- Mode automatique / manuel.
- Scénarios testables depuis l'interface.

## Architecture
- Context Observer : validation et réception des mesures simulées.
- Context Manager : normalisation des informations.
- Reasoning Engine : interprétation des données et estimation du délai de retour.
- Decision Engine : sélection d'une règle et d'une action.
- Environment Manager / Service : commande du climatiseur simulé.
- SQLite : état, observations d'arrivée et journal des décisions.

Cette réalisation est un prototype pédagogique inspiré d'Aura. Elle n'intègre pas le middleware original Aura et ne prétend pas en reproduire tous les composants internes.

## API
- `GET /api/health`
- `GET /api/state`
- `POST /api/sensors`
- `POST /api/evaluate`
- `POST /api/settings`
- `POST /api/arrivals`
- `GET /api/history`
- `POST /api/manual`
- `POST /api/reset`

## Tests
Depuis le dossier `backend`, après installation :
```powershell
.\venv\Scripts\python.exe -m pip install pytest
.\venv\Scripts\python.exe -m pytest tests -q
```

## Limites connues
- Le climatiseur est simulé : aucune commande physique n'est envoyée.
- Les capteurs sont simulés depuis l'interface.
- La prédiction EMA utilise les heures de retour saisies et ne constitue pas un modèle prédictif avancé.
- Le système ne remplace pas un dispositif de sécurité certifié.
