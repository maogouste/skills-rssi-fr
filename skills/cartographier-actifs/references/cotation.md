# Coter la criticité et la sensibilité

## Deux axes, jamais un seul

| Axe | Question | Ce qu'il pilote |
| --- | --- | --- |
| **Criticité** | Que perd-on si l'actif est indisponible ou altéré ? | Continuité, RTO/RPO, sauvegardes, redondance |
| **Sensibilité** | Que perd-on si son contenu est divulgué ? | Chiffrement, cloisonnement, habilitations, marquage |

Un annuaire public de l'organisation est critique et peu sensible. Un fichier de données biométriques archivées peut être très sensible et peu critique. Les fusionner en une note unique produit des mesures inadaptées dans les deux sens.

## Échelle par défaut

Proposer cette échelle si l'organisation n'en a pas, et **demander sa validation** avant de l'appliquer :

| Niveau | Criticité — indisponibilité | Sensibilité — divulgation |
| --- | --- | --- |
| 4 — Majeur | Arrêt d'un processus régalien ou vital, impact externe immédiat | Atteinte grave aux personnes, ou données classifiées |
| 3 — Élevé | Processus métier principal dégradé au-delà de la journée | Données personnelles sensibles, secrets d'affaires |
| 2 — Modéré | Gêne organisée, contournement possible | Données internes, préjudice limité |
| 1 — Faible | Impact isolé | Données publiques ou anonymisées |

Une échelle imposée sans validation produit un registre que l'organisation ne reconnaît pas. Une échelle interne existante prime toujours sur celle-ci.

## Justifier, toujours

Chaque cotation porte une justification en une phrase **et** la source qui l'étaye. Une cotation sans justification est une opinion déguisée en mesure.

Formes acceptables :

- « Criticité 4 — l'indisponibilité arrête la production des titres (source : `S-004`, PCA §2.1, RTO 4 h). »
- « Sensibilité 3 — contient des données personnelles de 45 000 usagers (source : `S-002`, extrait CMDB). »

Forme inacceptable :

- « Criticité 4 — application centrale. » (aucune source, aucun impact nommé)

## Quand la donnée manque

Ne pas coter par défaut, ne pas coter « au pire ». Écrire `non_cote` et ouvrir un `D-xxx` avec :

- ce qui manque précisément (un volume, un délai d'intolérance, la nature des données) ;
- qui détient l'information (propriétaire métier, DSI, DPO) ;
- ce que la cotation changerait si elle basculait d'un niveau à l'autre.

Coter « au pire par prudence » paraît responsable et ne l'est pas : cela sature la carte de niveaux 4, rend la priorisation impossible, et fait dépenser sur les mauvais actifs.

## RTO et RPO

Ce sont des **objectifs décidés**, pas des mesures. Trois valeurs à ne jamais confondre, et à noter séparément quand les sources les donnent :

| Valeur | Nature |
| --- | --- |
| RTO/RPO **cible** | Décidé par le métier, figure au PCA |
| RTO/RPO **contractuel** | Engagement d'un prestataire, figure au contrat |
| RTO/RPO **mesuré** | Constaté lors d'un test, avec sa date |

Un RTO mesuré meilleur que la cible ne remplace pas la cible. Un RTO jamais testé se note `non_teste` — c'est l'une des informations les plus utiles d'un registre.
