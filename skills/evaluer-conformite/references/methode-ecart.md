# Qualifier un écart

## Les quatre statuts

| Statut | Critère | Ce qu'il déclenche |
| --- | --- | --- |
| `conforme` | L'exigence est satisfaite **et** une preuve d'application datée existe | Rien, sinon le maintien |
| `ecart_mineur` | L'exigence est satisfaite en intention, la mise en œuvre est partielle ou l'enregistrement manque | Plan d'action avec échéance |
| `ecart_majeur` | L'exigence n'est pas satisfaite, ou un manquement systémique est constaté | Traitement prioritaire, remontée direction |
| `non_evalue` | Pas de preuve disponible, ou source non ouvrable | `D-xxx` — ce n'est **pas** un écart, et ce n'est pas une conformité |

`non_evalue` est le statut le plus important du pack. Il empêche les deux erreurs symétriques : compter comme conforme ce qu'on n'a pas vérifié, et compter comme écart ce qu'on n'a pas su chercher.

## Ne pas confondre quatre états

| État | Qui le prononce | Sur quoi |
| --- | --- | --- |
| **Déclaré** | L'organisation elle-même | Ce qu'elle affirme faire |
| **Conforme** | Un constat, à une date, sur un périmètre | Une preuve vérifiée |
| **Certifié** | Un organisme accrédité | Un système de management, avec une portée écrite |
| **Homologué** | Une autorité désignée | Un système d'information précis, pour une durée |

Un système certifié n'est pas homologué. Une organisation conforme sur un périmètre ne l'est pas ailleurs. Une déclaration n'engage que celui qui la lit. Ces confusions se retrouvent dans presque tous les documents internes : les relever plutôt que les propager.

## Le taux de conformité

Un pourcentage n'a de sens qu'accompagné de quatre éléments : le **dénominateur** (combien d'exigences, et lesquelles ont été exclues, avec le motif), le **périmètre**, la **date**, et la **nature de la preuve** retenue.

Trois formulations à ne jamais produire :

- « L'organisation est conforme à 72 %. » — conforme à quoi, sur quel périmètre, quand ?
- « Il ne reste que des non-conformités mineures. » — le nombre et l'échéance manquent.
- « La conformité sera atteinte après le projet. » — un projet planifié n'est pas une conformité.

Quand une exclusion est prononcée (une mesure jugée non applicable), elle porte **toujours** un motif écrit et un validateur nommé. Une exclusion sans motif est le premier point que relève un auditeur.

## Rattacher aux risques

Un écart isolé ne se priorise pas. Chaque `E-xxx` se rattache aux actifs (`A-xxx`) et risques (`R-xxx`) concernés — c'est ce qui permet de dire pourquoi tel écart passe avant tel autre, autrement que par ordre de numérotation du référentiel.

Un écart qui ne se rattache à aucun risque identifié signale l'une de deux choses : soit l'analyse de risques est incomplète, soit l'exigence ne porte pas de risque dans ce contexte et pourrait justifier une exclusion motivée. Les deux méritent d'être dites.

## Ce qui relève de la direction

Certains écarts ne sont pas des manquements techniques mais des **choix** : un budget non alloué, un délai accepté, un périmètre volontairement restreint, une mesure écartée pour raison métier.

Les qualifier comme tels et les remonter en `D-xxx` plutôt qu'en reproche. Un rapport qui traite un arbitrage de direction comme une faute d'exploitation se fait fermer la porte.
