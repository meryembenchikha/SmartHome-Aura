# Architecture SmartHome-Aura

## Chaîne de traitement
Capteurs simulés → Context Observer → Context Manager → Reasoning Engine → Decision Engine → Environment Manager → Service climatiseur simulé.

## Correspondance Aura-inspired
| Élément du prototype | Responsabilité |
|---|---|
| Context Observer | Observer et valider les événements de contexte |
| Context Manager | Construire une représentation cohérente du contexte |
| Reasoning Engine / Task Manager-inspired | Interpréter la situation et les habitudes |
| Decision Engine | Choisir l'action en fonction des règles |
| Environment Manager | Orchestrer le service disponible |
| ClimateService / Service Supplier-inspired | Exécuter la commande simulée |

Cette correspondance est conceptuelle. Elle ne constitue pas une intégration du middleware Aura original.

## Modèle de contexte
C(t) = {U(t), E(t), S(t)}
- U : présence, heure de retour attendue, habitudes.
- E : températures, fenêtre ouverte/fermée.
- S : mode automatique, état AC, température cible.

## Décision
1. Fenêtre ouverte : OFF.
2. Présent et température supérieure à la cible + seuil : ON.
3. Absent, retour dans la fenêtre d'anticipation et température élevée : ON.
4. Absent et aucun retour proche : OFF.
5. Température de confort atteinte : OFF.
6. Sinon : maintien de l'état actuel.

## Adaptation
La prédiction de retour est calculée par EMA sur les minutes de la journée, avec correction circulaire autour de minuit :
E(n) = E(n-1) + α × delta_circulaire.
