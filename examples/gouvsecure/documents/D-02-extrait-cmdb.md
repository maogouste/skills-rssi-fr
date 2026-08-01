# Extrait CMDB ServiceNow — applications et infrastructures critiques

Export du 2 mars 2026. Périmètre : actifs marqués « critique » ou « majeur ».
Exactitude déclarée du référentiel : > 95 % (source : indicateur DSI, revue trimestrielle).
Nombre total d'actifs suivis : 487.

| Réf. | Actif | Zone | Type | Propriétaire déclaré | Exploitant | RTO | RPO |
| --- | --- | --- | --- | --- | --- | --- | --- |
| CI-0012 | Chaîne de production des titres | B | Application métier | Marc Lefèvre | DSI | 4 h | 15 min |
| CI-0013 | Base souche (données biométriques) | B | Base de données | Marc Lefèvre | DSI | 4 h | 15 min |
| CI-0021 | Portail usager (téléservice) | A | Application | Nathalie Roche | OVHcloud (SecNumCloud) | 8 h | 1 h |
| CI-0022 | Back-office instruction | A | Application | *non renseigné* | DSI + TMA | 8 h | 1 h |
| CI-0031 | ERP / comptabilité (SAP S/4HANA) | A | Application | Jean Martin | DSI | 12 h | 4 h |
| CI-0032 | RH / paie (Cegid) | A | Application | Marie Petit | DSI | 24 h | 24 h |
| CI-0041 | Messagerie (Microsoft 365) | A | SaaS | Nathalie Roche | Microsoft | 4 h | 1 h |
| CI-0101 | Serveurs Zone A (25 : 15 Windows, 10 Linux) | A | Infrastructure | Nathalie Roche | DSI | — | — |
| CI-0102 | Serveurs Zone B (12, dédiés) | B | Infrastructure | Éric Vasseur | DSI | — | — |
| CI-0201 | Firewalls Palo Alto (PA-850 Paris, PA-440 Lyon/Bordeaux) | A/B | Réseau | Jean-Marc Perrin | DSI | — | — |
| CI-0301 | SIEM Splunk (500 Go/j, rétention 12 mois) | A | Sécurité | Karim Ben Salah | DSI | — | — |
| CI-0302 | EDR CrowdStrike Falcon (650 licences) | A | Sécurité | Karim Ben Salah | DSI | — | — |
| CI-0401 | Sauvegardes Veeam (3-2-1, copie Bordeaux) | A/B | Infrastructure | Nathalie Roche | DSI | — | — |

Note de l'Asset Manager (Paul Fontaine) : les postes de travail (650) sont suivis dans
un module distinct. Les équipements de production des titres ne sont pas dans le
périmètre de la CMDB IT.
