# Ce que vaut chaque source d'inventaire

Aucune source n'est complète. Les croiser, et **noter d'où vient chaque ligne**.

| Source | Fiable pour | Trompeuse sur |
| --- | --- | --- |
| **CMDB** (ServiceNow, GLPI…) | Ce qui a été déclaré et suivi | Le shadow IT, les actifs de production spécifiques, les prestataires. Un taux d'exactitude annoncé est déclaratif. |
| **Scan réseau / découverte** | Ce qui répond sur le réseau au moment du scan | Les actifs éteints, hors réseau, cloisonnés, ou dans une zone non scannée |
| **Schéma d'architecture** | L'intention de conception | L'état réel, souvent en retard de plusieurs mois |
| **Contrats et factures** | Les prestataires, licences, hébergements — souvent la seule trace du SaaS | Ce qui est gratuit ou payé sur carte bancaire d'un service |
| **PSSI et politiques** | Les règles, les zones, les interdits | Ce qui est réellement appliqué |
| **Comptes rendus de comité** | Les projets en cours, les tensions, les décisions | Les faits : un comité rapporte des allégations autant que des constats |
| **Entretiens métier** | Les processus réels et les contournements | Rien n'est vérifiable sans trace écrite : marquer `declaratif` |

## Le cas des actifs invisibles

Quatre familles échappent systématiquement aux inventaires et doivent être cherchées explicitement :

1. **Les équipements de production spécifiques** — machines industrielles, équipements médicaux, stations d'enrôlement, automates. Souvent sous OS non maintenu, non patchables par contrainte constructeur, absents de la CMDB IT.
2. **Le SaaS de service** — outils souscrits par un métier sans passer par la DSI.
3. **Les accès prestataires** — comptes de télémaintenance, VPN éditeur, accès TMA.
4. **Les données**, en tant que telles. Une base est un actif ; ce qu'elle contient en est un autre, avec une sensibilité propre et une durée de conservation propre.

Si aucune de ces familles n'apparaît dans les sources fournies, ce n'est pas qu'elles sont absentes : c'est qu'elles n'ont pas été cherchées. Le signaler dans le registre plutôt que de produire une carte faussement complète.

## Marquage de provenance

Chaque ligne du registre porte la source qui l'établit, et son statut :

| Statut | Sens |
| --- | --- |
| `documente` | Établi par une source écrite datée |
| `declaratif` | Rapporté oralement ou en réunion, non vérifié |
| `deduit` | Inféré par recoupement — la déduction doit être écrite |
| `manquant` | Absent des sources, identifié comme trou |

Un registre où toutes les lignes sont `documente` est presque toujours le signe qu'on n'a pas cherché assez loin.
