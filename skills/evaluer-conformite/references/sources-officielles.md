# Sources officielles citables

## Whitelist V1

Seules ces autorités peuvent être citées comme fondement d'une exigence. Chaque citation exige l'URL directe, la date de consultation et la version du texte.

| Autorité | Domaine | Ouvrable |
| --- | --- | --- |
| **ANSSI** (`cyber.gouv.fr`) | Guides, référentiels, RGS, SecNumCloud, EBIOS RM, PSSI-E | oui |
| **Legifrance** | Droit français en vigueur, transpositions | oui |
| **EUR-Lex** | NIS2, RGPD, DORA, CRA, actes d'exécution | oui |
| **CNIL** | Délibérations, référentiels, recommandations, lignes directrices | oui |
| **ENISA** | Guides et cadres européens | oui |
| **NIST** | CSF, SP 800-*, glossaires | oui |
| **CERT-FR** | Alertes, avis, bulletins | oui |
| **Autorités sectorielles** (ACPR, ARCEP, ASN… selon le secteur) | Doctrine sectorielle | oui |

Une source secondaire — billet de blog, article, éditeur, cabinet, wiki, réponse d'un modèle — peut fournir un **terme de recherche** ou une piste. Elle ne devient jamais une autorité citée dans un rapport d'écart.

## Normes payantes : régime particulier

| Norme | Statut |
| --- | --- |
| ISO/IEC 27001, 27002, 27005, 22301, 42001 | **Payantes, non ouvrables** |

La structure d'annexe A (numéros et intitulés de mesures) circule largement et sert de grille de travail. Le **texte** des exigences, lui, ne peut être ni cité ni reconstitué.

Conduite à tenir :

1. demander à l'organisation son exemplaire de la norme ;
2. à défaut, marquer chaque exigence concernée `source_non_ouvrable` ;
3. travailler sur ce qui est vérifiable sans le texte : l'existence des documents, leur date, leur validation, leurs enregistrements d'application ;
4. ne jamais écrire « la norme exige que… » sans le texte sous les yeux.

Un rapport qui affiche `source_non_ouvrable` sur les exigences ISO est **plus utile** qu'un rapport qui les paraphrase de mémoire : il dit exactement ce qu'il faut aller chercher.

## Vérifier la version

Trois pièges récurrents :

- **Une directive européenne n'est pas directement applicable.** Ce qui s'applique est la transposition nationale, avec ses délais et ses écarts. Vérifier l'état de la transposition avant de citer une obligation.
- **Un texte modifié** : vérifier la version en vigueur à la date de l'analyse, pas la version d'origine.
- **Un guide non contraignant** n'est pas une obligation. Distinguer explicitement : obligation légale, exigence de certification, recommandation d'autorité, bonne pratique.

Cette distinction figure dans chaque ligne du rapport d'écart. La confondre fait perdre la crédibilité d'un rapport auprès d'une direction juridique en une seule lecture.

## Format d'une source

Chaque `S-xxx` porte : le titre officiel, l'autorité, la date du texte, la version, l'identifiant (numéro d'article, de mesure, de délibération), l'URL directe, la date de consultation, et le passage utile.

Limiter le verbatim. Préférer une reformulation fidèle avec la localisation précise, sauf lorsque le libellé exact porte l'obligation.
