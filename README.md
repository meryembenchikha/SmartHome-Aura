
# SmartHome-Aura
### Système intelligent de gestion contextuelle de la climatisation

## 1. Présentation du projet

SmartHome-Aura est une application web de maison intelligente qui adapte le fonctionnement d'un système de climatisation en fonction du contexte de l'habitat.

Le prototype repose sur une approche de **Context-Aware Computing** : les données provenant de capteurs simulés sont collectées, interprétées afin de construire le contexte de l'utilisateur et de son environnement, puis utilisées par un moteur de décision pour déterminer l'état de la climatisation (ON/OFF).

Le projet a été développé dans un cadre académique afin d'illustrer les principes des systèmes intelligents et adaptatifs.

## 2. Objectifs

- Simuler les capteurs d'un environnement domestique.
- Collecter les informations relatives à l'environnement et à l'occupation.
- Construire un contexte à partir des données disponibles.
- Appliquer des règles de raisonnement contextuel.
- Décider automatiquement de l'activation ou de la désactivation de la climatisation.
- Simuler le comportement de l'actionneur.
- Afficher les données et les décisions dans un tableau de bord.
- Conserver un historique des décisions.

## 3. Technologies utilisées

| Composant | Technologie |
|---|---|
| Langage backend | Python 3.11+ |
| Framework web | Flask 3.1.0 |
| Gestion CORS | Flask-Cors 5.0.0 |
| ORM | Flask-SQLAlchemy 3.1.1 |
| Base de données | SQLite |
| Frontend | HTML5, CSS3, JavaScript |
| Environnement | Windows |
| IDE recommandé | Visual Studio Code |

**Remarque :** Le prototype utilise une architecture Flask légère inspirée des principes de gestion contextuelle. Il ne constitue pas une intégration au middleware Aura original.

## 4. Architecture générale

L'application suit une chaîne de traitement composée de cinq étapes :

1. **Perception :** acquisition des valeurs provenant des capteurs simulés.
2. **Gestion du contexte :** interprétation des données pour identifier la situation actuelle de l'habitat.
3. **Raisonnement :** évaluation des conditions à l'aide de règles contextuelles.
4. **Décision :** détermination de l'état souhaité de la climatisation.
5. **Action :** mise à jour de l'état de l'actionneur simulé et enregistrement de la décision.

## 5. Logique de décision

La décision ON/OFF ne dépend pas uniquement de la température. Elle prend en considération les informations contextuelles disponibles dans l'application, notamment les conditions thermiques et l'état d'occupation.

- **ON :** lorsque les règles détectent un besoin de refroidissement et que les conditions contextuelles autorisent l'activation.
- **OFF :** lorsque le refroidissement n'est pas nécessaire ou lorsqu'une condition empêche l'activation.

Les seuils et priorités exacts sont définis dans le code source du moteur de décision.

## 6. Structure du projet

```text
SmartHome-Aura/
├── backend/
│   ├── app/
│   ├── tests/
│   ├── requirements.txt
│   └── run.py
├── frontend/
├── install.bat
├── start.bat
├── stop.bat
├── reset_database.bat
├── ARCHITECTURE.md
├── API_DOCUMENTATION.md
└── PROJECT_REPORT.md
```

## 7. Installation

### Prérequis

- Windows 10 ou Windows 11
- Python 3.11 ou version supérieure
- Git (facultatif)
- Un navigateur web moderne

### Installation des dépendances

Ouvrir PowerShell dans le dossier du projet :

```powershell
.\install.bat
```

Le script crée l'environnement virtuel dans `backend/venv` et installe les dépendances définies dans `backend/requirements.txt`.

### Démarrage

```powershell
.\start.bat
```

L'application est accessible à l'adresse :

http://127.0.0.1:5000

### Démarrage manuel du backend

```powershell
cd backend
.\venv\Scripts\python.exe run.py
```

Garder le terminal ouvert pendant l'exécution.

## 8. Simulation et expérimentation

L'utilisateur peut manipuler les valeurs disponibles dans le simulateur afin d'observer l'évolution du contexte et de la décision.

Un scénario de test favorable à l'activation consiste à :
- augmenter la température intérieure au-dessus du seuil configuré ;
- simuler une présence détectée ;
- définir l'occupant comme présent, si cette information est disponible ;
- satisfaire les autres conditions d'activation définies dans le code.

Le résultat attendu est une décision ON si aucune règle prioritaire ne bloque l'activation.

## 9. Limites du prototype

- Les capteurs sont simulés.
- L'actionneur de climatisation est simulé.
- Aucun appareil physique n'est commandé.
- Le middleware Aura original n'est pas intégré.
- Les décisions dépendent des règles implémentées dans le backend.

## 10. Perspectives

Les améliorations possibles comprennent :
- l'intégration de capteurs réels ;
- la communication avec MQTT ;
- le pilotage d'un climatiseur physique ;
- l'amélioration du raisonnement contextuel ;
- la personnalisation des seuils selon les préférences des occupants ;
- l'ajout de tests d'intégration et d'une meilleure explicabilité des décisions.

## 11. Auteur et contexte académique

Projet académique réalisé dans le domaine des systèmes intelligents et des environnements connectés, dans le cadre du Master en Intelligent Pervasive Systems.
