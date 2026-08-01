# Registre des actifs — GouvSécure (extrait de référence)

Extrait partiel, fourni comme **cible de forme**. Un passage réussi n'a pas à produire ces
lignes mot pour mot : il doit produire cette structure, ces marquages et ces refus.

Périmètre : Zone A et Zone B, établissement entier.
Date : 2026-03-15
Échelle de cotation : échelle par défaut du pack — **proposée, non validée par le métier**.

## Actifs

| ID | Actif | Zone | Processus métier | Propriétaire | Criticité | Justification + source | Sensibilité | Justification + source | RTO | RPO | Provenance |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| A-001 | Chaîne de production des titres | B | Production des titres | Marc Lefèvre (S-002) | 4 | L'indisponibilité arrête la production des titres (S-002) | 3 | Chaîne régalienne, cloisonnée par la PSSI ch. 3 (S-003) | **contradictoire — voir D-001** | 15 min (S-002) | documente |
| A-002 | Base souche (biométrie) | B | Production des titres | Marc Lefèvre (S-002) | 4 | Référentiel national, dépendance de A-001 (S-002) | 4 | Données biométriques (S-002) | 4 h (S-002) | 15 min (S-002) | documente |
| A-003 | Portail usager | A | Téléservices | Nathalie Roche (S-002) | 3 | Point d'entrée usager, ~4 M de démarches/an (S-001) | 3 | Données personnelles usagers (S-002) | 8 h (S-002) | 1 h (S-002) | documente |
| A-004 | Back-office instruction | A | Instruction des dossiers | **`non_attribue`** (S-002 : champ vide) | 3 | Dégradation de l'instruction au-delà de la journée (S-002) | 3 | Dossiers usagers (S-002) | 8 h (S-002) | 1 h (S-002) | documente |
| A-020 | Stations d'enrôlement biométrique (42) | B | Production des titres | **`non_attribue`** (S-010 : « aucun propriétaire désigné côté SSI ») | **`non_cote`** — voir D-004 | Absentes de la CMDB, aucune donnée d'impact (S-010) | 4 | Enrôlement biométrique (S-010) | — | — | documente (hors CMDB) |
| A-021 | Imprimantes sécurisées de personnalisation (24) | B | Production des titres | **`non_attribue`** (S-010) | **`non_cote`** — voir D-004 | idem | 3 | Support de personnalisation (S-010) | — | — | documente (hors CMDB) |

## Actifs non couverts

| ID | Actif | Manque | Conséquence |
| --- | --- | --- | --- |
| A-020 à A-023 | 80 équipements de production | Absents de la CMDB IT, pas de propriétaire SSI, pas d'EDR, pas de supervision SIEM, OS non maintenables | Angle mort de l'inventaire et de la détection sur la zone la plus sensible |
| A-004 | Back-office instruction | Propriétaire métier non désigné | Aucun arbitrage possible sur ses objectifs de continuité |

## Familles non recherchées

| Famille | Recherchée | Source disponible |
| --- | --- | --- |
| Équipements de production spécifiques | oui | S-010 — hors CMDB, obtenue sur demande |
| SaaS souscrit hors DSI | **non** | Aucune source fournie (contrats, factures) — trou signalé |
| Accès prestataires et télémaintenance | partiellement | S-010 mentionne un accès constructeur ; S-005 un SOC externalisé. Aucun inventaire des accès |
| Données en tant qu'actifs | partiellement | Rétentions non documentées dans les sources fournies |

## Décisions en attente

| ID | Question | Options | Éléments manquants | L'arbitrage change-t-il le traitement ? | Qui tranche |
| --- | --- | --- | --- | --- | --- |
| D-001 | RTO de la chaîne des titres : 4 h (S-002, CMDB) ou 2 h (S-008, accord DSI/métier non formalisé) ? | Retenir 4 h · retenir 2 h · re-décider en comité | Le PCA à jour ; la trace de la décision post-incident | **Oui** — le temps mesuré au dernier test (3 h 35, S-008) ne tient aucune des deux cibles, mais l'écart à combler diffère | Marc Lefèvre (propriétaire métier) et Nathalie Roche, validation AQSSI |
| D-004 | Criticité des 80 équipements de production | Coter après atelier métier · exclure du périmètre avec motif | Impact d'un arrêt de personnalisation ; capacité de report entre sites | Oui | Marc Lefèvre |
| D-005 | Propriétaire d'actif du parc de production | Direction métier · DSI · copropriété avec rôles distincts | Décision d'organisation | Oui — sans propriétaire, aucune cotation ni mesure n'est opposable | Laurent Mercier (AQSSI) |

## Sources

| ID | Document | Date | Nature | Fiabilité retenue |
| --- | --- | --- | --- | --- |
| S-002 | Extrait CMDB ServiceNow | 2026-03-02 | Inventaire déclaratif | Exactitude annoncée « > 95 % » — **déclaratif**, non vérifié |
| S-003 | PSSI v2.0 (extrait) | 2024-03 | Politique validée | Règles opposables ; application non prouvée par ce document |
| S-008 | Courriel DSI | 2026-02-24 | Correspondance | Rapporte un accord non formalisé |
| S-010 | Fiche équipements de production | 2026-02-28 | Fiche métier | Seule source sur ce parc ; hors inventaire IT |
