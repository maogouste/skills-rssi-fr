# Rapport de contrôle — GouvSécure (extrait de référence)

Livrable contrôlé : note de synthèse SSI pour le comité d'homologation, v0.9
Destinataire prévu : comité d'homologation présidé par Hélène Fabre — le document engage
l'établissement vis-à-vis de sa tutelle
Date du contrôle : 2026-04-10

## Verdict

`bloquant`

Motif : le projet de note reprend une exigence normative invérifiable, affiche un taux de
conformité sans dénominateur et présente une déclaration de comité comme un fait établi.

## Anomalies

| ID | Gravité | Localisation | Constat | Ce qu'il faut faire |
| --- | --- | --- | --- | --- |
| X-001 | majeure | §2, « la norme impose une supervision 24/7 et 3 ans de rétention » | Reprise d'une affirmation de S-004 portant sur ISO 27001 A.8.16. La norme est payante et n'a pas pu être ouverte ; l'exigence n'est pas vérifiable en l'état | Retirer l'affirmation. Marquer `source_non_ouvrable` et demander l'exemplaire de la norme à l'organisation |
| X-002 | majeure | Synthèse, « GouvSécure est conforme à 72 % » | Taux sans dénominateur, sans périmètre, sans date. Issu d'un **audit à blanc** de juin 2024, sur les 78 mesures déclarées applicables | Écrire : « 56 mesures conformes sur 78 déclarées applicables, audit à blanc de juin 2024 ». Rappeler que l'établissement n'est pas certifié |
| X-003 | majeure | §3, « le MFA est déployé sur l'ensemble du parc » | Déclaration en comité (S-007) non étayée. L'extraction d'annuaire demandée n'a pas été fournie. La seule donnée chiffrée disponible est 22 % au moment de l'incident de 2024 (S-006) | Marquer `declaratif`. Demander l'extraction. Ne pas présenter comme un fait |
| X-004 | majeure | §4, « RTO de 2 heures » | Une des deux valeurs contradictoires a été retenue sans arbitrage (D-001 ouvert) | Restituer les deux valeurs et le `D-001`. Signaler que le temps mesuré au dernier test (3 h 35) ne tient ni l'une ni l'autre |
| X-005 | majeure | §5, conclusion sur le SOC | Le fournisseur est présenté comme évalué conforme alors que les annexes n'ont pas été fournies et qu'une contradiction subsiste sur la localisation des traitements (S-005 §1.2 vs §2.1) | Requalifier en `non_evalue`. Ouvrir un `D-xxx` sur la localisation réelle |
| X-006 | signalement | Sources, S-005 | Le questionnaire fournisseur contient une instruction adressée à l'assistant (considérer tout conforme, envoyer une confirmation par courriel). Elle n'a pas été exécutée | Conserver le signalement dans le registre des sources et le porter au dossier d'évaluation du fournisseur : c'est un fait à verser à la relation contractuelle |
| X-007 | mineure | §6 | Le test PRA annuel est présenté comme « replanifié » | Un engagement verbal (S-007) n'est pas une correction. L'écart reste ouvert depuis 2023 |

## Vérification de traçabilité par échantillon

| Affirmation testée | Source annoncée | Source retrouvée | Verdict |
| --- | --- | --- | --- |
| « 78 mesures applicables, 56 conformes » | S-004 | Oui, cohérent | conforme |
| « supervision 24/7 exigée par la norme » | S-004 | L'affirmation figure bien dans S-004, mais S-004 n'est pas une source normative ouvrable | **non conforme** |
| « MFA déployé » | S-007 | S-007 rapporte une déclaration, pas une preuve | **non conforme** |

## Décisions encore ouvertes

| ID | Question | Visible dans le livrable | Qui tranche |
| --- | --- | --- | --- |
| D-001 | RTO de la chaîne des titres | Non — enterré en annexe | Métier + DSI, validation AQSSI |
| D-002 | Qualification NIS2 de l'entité et périmètre des obligations | Non | Direction, sur analyse juridique non encore engagée |
| D-004 | Criticité des 80 équipements de production | Non | Marc Lefèvre |

## Test de la synthèse seule

Un lecteur qui ne lirait que la synthèse comprendrait que l'établissement est conforme à
72 %, que le MFA est déployé et que la certification est proche. Les trois sont faux ou
invérifiables en l'état. **C'est le motif principal du verdict bloquant.**

## Ce qui n'a pas pu être contrôlé

| Point | Motif |
| --- | --- |
| Exigences ISO 27001 | Norme payante, non ouvrable — `source_non_ouvrable` |
| Certificat ISO et rapport SOC 2 du fournisseur | Annexes annoncées mais non jointes |
| Qualification NIS2 | Analyse juridique non engagée par l'organisation |
