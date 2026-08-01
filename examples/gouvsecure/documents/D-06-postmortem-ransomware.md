# Post-mortem — incident ransomware du 15 janvier 2024

Rédigé par Karim Ben Salah, RSSI. Version 1.2, mars 2024.
Diffusion : comité SSI, direction générale, tutelle.

## Chronologie

| Horodatage | Événement |
| --- | --- |
| 15/01 matin | Ouverture d'une pièce jointe « Facture urgente.pdf » par Marie Costa, agent d'instruction, poste PC-INSTR-12 |
| 15/01 08:32 | Détection par l'EDR CrowdStrike |
| 15/01 08:35 | Confinement du poste (3 minutes après détection) |
| 15/01 matin | Constat de propagation par les partages réseau : 12 serveurs Zone A atteints |
| 15/01 journée | Suspension du sas d'échange vers la Zone B |
| 15/01 15:58 | Fin de la restauration des serveurs depuis les sauvegardes Veeam de 02:00 (6 h 28) |
| 16/01 | Déclaration ANSSI / CERT-FR |
| 16/01 | Notification CNIL (36 h après détection) |
| 16/01 | 47 usagers contactés (moins de 24 h) |
| 19/01 | Réouverture du sas Zone A / Zone B |
| 05/02 | Retour au fonctionnement nominal |

## Impacts

- **Zone B préservée.** Aucune atteinte à la chaîne des titres ni à la base souche.
- Trois semaines de fonctionnement en mode dégradé.
- Coût estimé à 2,5 M€ : 1,3 M€ de coûts directs, 1,2 M€ de coûts indirects.
- Assurance : 2 M€ pris en charge (80 %), franchise de 100 k€.
- Rançon non payée, conformément à la doctrine de l'État.

## Causes

1. Sensibilisation insuffisante (35 % du personnel formé à la date de l'incident).
2. Cloisonnement interne insuffisant en Zone A : la propagation par partages réseau
   n'a rencontré aucune segmentation.
3. Absence de MFA sur les comptes concernés.

## Suites décidées

- Plan de sensibilisation annuel généralisé.
- Déploiement du MFA (22 % de couverture à la date de l'incident, cible 100 %).
- Revue de la segmentation de la Zone A.
