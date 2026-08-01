# Coter un risque sans inventer

## Le problème

Une cotation est un chiffre. Un chiffre a l'air d'une mesure. Dans la plupart des analyses, c'est un avis — parfois un bon avis, mais un avis. Le pack n'interdit pas de coter : il interdit de **masquer d'où vient la cotation**.

Chaque valeur portée au registre indique son fondement :

| Fondement | Ce que c'est | Exemple |
| --- | --- | --- |
| `mesure` | Une donnée observée dans l'organisation | 3 incidents de ce type en 24 mois (registre d'incidents) |
| `atelier` | Un consensus d'atelier, avec la date et les participants | Gravité 4 validée en atelier 1 du 12/04, métier + DSI + DPO |
| `referentiel` | Une statistique sectorielle citée et ouverte | Panorama de la menace ANSSI, avec la référence exacte |
| `non_cote` | Pas de fondement disponible | → `D-xxx` |

Une cotation sans fondement noté n'entre pas au registre.

## Gravité

Se cote sur la **valeur métier** atteinte, à partir des impacts : mission, usagers ou clients, finances, juridique et réglementaire, image, personnes.

Deux règles :

1. **La gravité ne dépend pas de la probabilité.** Un événement rare et catastrophique reste de gravité maximale.
2. **La gravité se valide par le métier**, pas par la SSI. Le RSSI propose une échelle et des exemples ; le propriétaire du processus dit ce qu'il perd.

Si l'échelle n'a pas été validée par le métier, la marquer `echelle_non_validee` et le rappeler dans chaque livrable qui s'en sert.

## Vraisemblance

Se cote en atelier 4, sur un **mode opératoire décrit par étapes**. Ce qui la fait monter : un chemin court, des prérequis faibles, un mode opératoire documenté publiquement, une exposition externe, l'absence de détection à une étape.

Ne jamais coter la vraisemblance :

- d'un risque énoncé en une ligne sans mode opératoire ;
- par analogie avec une autre organisation — la vraisemblance dépend de l'exposition réelle et des mesures en place ;
- en confondant fréquence sectorielle et vraisemblance locale. Une famille d'attaque très fréquente peut être peu vraisemblable ici si le chemin est coupé, et l'inverse est vrai.

## L'interdit central

**Ne jamais coter « au pire » par prudence.** C'est le réflexe le plus répandu et le plus coûteux : il sature le registre de rouge, rend la priorisation impossible, fait dépenser sur les mauvais risques, et discrédite la démarche auprès de la direction dès le deuxième passage.

Quand la donnée manque, écrire `non_cote` et ouvrir un `D-xxx` qui porte :

- ce qui manque exactement ;
- qui détient l'information ;
- **ce que la décision changerait** — si le risque reste critique quelle que soit la valeur retenue, le dire : l'arbitrage devient inutile et on peut traiter tout de suite.

Ce dernier point vaut la peine : il évite de bloquer un plan de traitement sur une donnée qui ne change rien.

## Risque résiduel

Après mesures, un risque résiduel se recote **explicitement**, avec l'effet attendu de chaque mesure et la date à laquelle la mesure sera effective. Un plan de traitement qui affiche des risques résiduels faibles alors qu'aucune mesure n'est encore déployée décrit un futur, pas un état : le marquer `residuel_projete` tant que les mesures ne sont pas en service et vérifiées.
