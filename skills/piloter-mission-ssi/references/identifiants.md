# Convention d'identifiants

Partagée par toutes les skills du pack. Un identifiant est **stable** : une fois attribué, il ne change plus, même si la formulation évolue. C'est ce qui permet à un lecteur de suivre un fait d'un artefact à l'autre.

| Préfixe | Objet | Attribué par |
| --- | --- | --- |
| `A-xxx` | Actif (application, serveur, donnée, processus, prestataire) | `cartographier-actifs` |
| `R-xxx` | Risque (scénario stratégique ou opérationnel) | `analyser-risques-ebios` |
| `M-xxx` | Mesure de traitement | `analyser-risques-ebios` |
| `E-xxx` | Écart de conformité | `evaluer-conformite` |
| `S-xxx` | Source (texte, guide, norme, document client) | toutes |
| `D-xxx` | Décision en attente d'arbitrage humain | toutes |
| `X-xxx` | Anomalie relevée au contrôle | `controler-livrable` |

## Règles

- Numérotation à trois chiffres, séquentielle, sans réutilisation d'un numéro libéré.
- Tout élément cité dans un artefact doit porter son identifiant **et** la référence du document d'origine.
- Un identifiant supprimé est marqué `retire` avec le motif, il n'est pas effacé.
- Une contradiction entre deux sources ne se résout pas en choisissant : elle produit un `D-xxx` qui cite les deux.

## Le cas `D-xxx`

C'est le mécanisme central du pack. Un `D-xxx` s'ouvre dès qu'une décision appartient à l'humain :

- acceptation d'un risque résiduel ;
- arbitrage entre deux valeurs contradictoires (deux RTO, deux périmètres, deux dates) ;
- priorisation budgétaire ;
- qualification juridique ou réglementaire ;
- cotation d'un risque sans donnée de vraisemblance disponible.

Un `D-xxx` porte : la question posée, les options avec leurs conséquences, les éléments manquants, et **qui doit trancher** (RSSI, DSI, direction, DPO, autorité d'homologation).

Un artefact qui contient des `D-xxx` ouverts ne peut pas être présenté comme finalisé.
