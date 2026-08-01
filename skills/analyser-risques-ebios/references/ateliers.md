# Les cinq ateliers EBIOS Risk Manager

Méthode publiée par l'ANSSI. Le guide de référence est ouvrable et doit être consulté plutôt que restitué de mémoire : voir la whitelist de `evaluer-conformite`.

## Atelier 1 — Cadrage et socle de sécurité

Produit : périmètre, **valeurs métier**, **biens supports**, **événements redoutés** cotés en gravité, socle de sécurité et ses écarts.

| Notion | Définition opérationnelle | Erreur fréquente |
| --- | --- | --- |
| Valeur métier | Un processus ou une information dont la perte fait mal à la mission | Lister des applications à la place |
| Bien support | Ce sur quoi repose une valeur métier : serveur, réseau, personne, prestataire, local | Oublier les personnes et les prestataires |
| Événement redouté | Atteinte à une valeur métier, formulée en impact métier, cotée en **gravité** | Le formuler en termes techniques |

Le **socle de sécurité** est l'ensemble des référentiels que l'organisation s'impose ou subit. Il s'inventorie avec ses écarts constatés — un socle déclaré sans écart est presque toujours un socle non évalué.

## Atelier 2 — Sources de risque et objectifs visés

Produit : couples **SR/OV** retenus, avec le motif de sélection **et le motif d'écartement** pour les autres.

Une source de risque est un **acteur** : groupe cybercriminel, État, concurrent, hacktiviste, prestataire, agent interne mécontent, agent négligent. Un objectif visé est ce qu'il cherche : gain financier, espionnage, déstabilisation, sabotage, revanche.

La sélection se fait sur deux critères explicites : la **motivation** de la source vis-à-vis de cette organisation précise, et ses **ressources**. Une source retenue sans motivation documentée est un copier-coller.

## Atelier 3 — Scénarios stratégiques

Produit : **cartographie de menace de l'écosystème**, **scénarios stratégiques** (chemins d'attaque de haut niveau), **mesures de sécurité sur l'écosystème**.

La cartographie de l'écosystème cote chaque partie prenante sur sa **dangerosité** (dépendance, pénétration, maturité, confiance). C'est l'apport le plus distinctif de la méthode : le chemin d'attaque le plus court passe souvent par un tiers, pas par le périmètre.

Un scénario stratégique se lit comme une phrase : *une source de risque* atteint *un objectif visé* en passant par *une partie prenante ou un point d'entrée*, pour produire *un événement redouté*.

## Atelier 4 — Scénarios opérationnels

Produit : **modes opératoires** techniques des scénarios retenus, cotés en **vraisemblance**.

Le mode opératoire se décrit par étapes (connaître, entrer, trouver, exploiter). C'est le seul endroit où la vraisemblance se cote, parce que c'est le seul endroit où l'on sait de quoi on parle.

Les étapes s'appuient sur des bases de connaissance ouvrables — ATT&CK, CAPEC, CWE, CVE — qui documentent le mode opératoire et fondent sa vraisemblance : voir `sources-menaces.md`. Une technique citée renvoie à sa fiche, jamais à un dire d'expert.

## Atelier 5 — Traitement du risque

Produit : **plan de traitement** (`M-xxx`), **risques résiduels**, **acceptation**.

Chaque mesure porte : le ou les risques traités, le type (technique, organisationnelle, humaine), le responsable nommé, l'échéance, le coût, et l'effet attendu sur la vraisemblance ou la gravité.

Une mesure qui ne se rattache à aucun risque est une dépense sans justification : la signaler.

Un risque résiduel accepté porte **une personne nommée, une date, une durée de validité et les conditions de réexamen**. Sans ces quatre éléments, l'acceptation n'existe pas — et l'agent ne la prononce jamais.

## Fréquence de révision

Une analyse EBIOS RM est un cycle, pas un livrable. Elle se révise sur événement : changement de périmètre, incident majeur, nouveau service, évolution réglementaire, changement dans l'écosystème. Signaler la date de la dernière révision et ce qui a changé depuis.
