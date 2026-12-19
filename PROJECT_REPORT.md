# Rapport de projet — SmartHome-Aura

## 1. Problématique
Les systèmes de climatisation commandés manuellement ou par horaires fixes ne tiennent pas toujours compte de la présence, des habitudes et des conditions environnementales. Le projet explore une gestion proactive fondée sur le contexte.

## 2. Objectifs
Concevoir un prototype Web qui collecte un contexte, l'interprète, anticipe un retour utilisateur et déclenche une action simulée explicable.

## 3. Modélisation du contexte
Le contexte est structuré en trois dimensions : utilisateur (présence et habitudes), environnement (températures et fenêtre), système (état AC et paramètres).

## 4. Context sensing
Des capteurs logiciels simulés fournissent les mesures. Une horloge de simulation indépendante permet de reproduire des scénarios.

## 5. Context reasoning
Le moteur dérive des faits tels que « température élevée », « utilisateur présent » et « retour proche ». Une EMA met à jour l'heure de retour estimée à partir des observations saisies.

## 6. Prise de décision
Un ensemble de règles ordonnées sélectionne ON, OFF ou maintien de l'état. Chaque décision est enregistrée avec son contexte et sa justification.

## 7. Adaptation
Le système adapte son anticipation à l'évolution des heures de retour observées. Les seuils et paramètres sont configurables.

## 8. Architecture inspirée d'Aura
Le prototype sépare observation, gestion du contexte, raisonnement, décision, gestion de l'environnement et service. Cette séparation reprend des principes de systèmes sensibles au contexte. Il s'agit d'une architecture inspirée et non du middleware Aura original.

## 9. Limites
Les capteurs et l'actionneur sont simulés. La prédiction repose sur une EMA simple et les observations saisies par l'utilisateur. Aucune économie d'énergie réelle n'a été mesurée.

## 10. Perspectives
Intégration de capteurs ESP32, connexion à un actionneur réel sécurisé, enrichissement du modèle prédictif, évaluation sur un jeu de données réel et comparaison expérimentale avec une commande fixe.
