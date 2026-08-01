# Bases de connaissance de menaces

Ces bases servent à **décrire un mode opératoire** (atelier 4) et à **étayer une
vraisemblance** — jamais à fonder une exigence. Elles ne sont pas dans la whitelist
de `evaluer-conformite` : une technique d'attaquant n'est pas une obligation. La
confusion des deux registres est une faute de fond dans un rapport.

Toutes sont gratuites, ouvrables et maintenues par **MITRE**, société américaine
sans but lucratif opérant des centres de R&D pour l'État fédéral. Elles se citent
entre elles, ce qui donne une traçabilité continue du comportement observé jusqu'à
la vulnérabilité concrète.

## La chaîne, de l'atelier 4

| Base | Ce qu'elle apporte au mode opératoire | Identifiant |
| --- | --- | --- |
| **ATT&CK** (`attack.mitre.org`) | Tactiques et techniques **réellement observées** chez des groupes. Le *comment*, par étapes — aligné sur le séquençage EBIOS (connaître, entrer, trouver, exploiter) | `T1566`, `T1190`… |
| **CAPEC** (`capec.mitre.org`) | Le **pattern d'attaque** générique, un cran plus abstrait qu'ATT&CK. Utile quand aucun groupe n'est attribué mais que le mécanisme est connu | `CAPEC-66` |
| **CWE** (`cwe.mitre.org`) | La **faiblesse** exploitée par une étape. Le maillon qui relie un mode opératoire à sa cause technique | `CWE-89` |
| **CVE** (`cve.org`) | La **vulnérabilité précise et publique**. Ce qui transforme « théoriquement possible » en « exploitable ici, aujourd'hui » | `CVE-2024-XXXXX` |

La chaîne se lit dans l'ordre : une technique **ATT&CK** met en œuvre un pattern
**CAPEC**, qui exploite une faiblesse **CWE**, matérialisée par une **CVE** sur le
système analysé. Chaque cran est ouvrable et se cite par son identifiant natif.

## Ce que ces bases justifient — et ce qu'elles ne justifient pas

`cotation-risque.md` fait monter la vraisemblance sur « un mode opératoire documenté
publiquement ». **C'est exactement ce que ces bases prouvent** : que le mode
opératoire est connu, outillé, à la portée de la source retenue. Elles donnent le
fondement citable d'une cotation, au lieu d'un dire d'expert.

Elles ne prouvent **pas** que l'organisation est vulnérable. Une technique existe
dans ATT&CK indépendamment de tout système ; une CVE ne compte que si le composant
affecté est présent, exposé et non corrigé. Le raccourci « c'est dans ATT&CK donc
c'est vraisemblable » est le piège à éviter : la vraisemblance se cote sur
l'**exposition et les prérequis dans ce système précis**, pas sur l'existence de la
technique. La base fournit le mode opératoire ; le contexte fournit la cotation.

## Pour l'atelier 5

**D3FEND** (`d3fend.mitre.org`) est le miroir défensif d'ATT&CK : à chaque technique
offensive, les contre-mesures qui la neutralisent ou la détectent. Sa place est le
plan de traitement (atelier 5), pour relier une mesure `M-xxx` à la technique
qu'elle réduit — pas la construction des scénarios.

## Ne pas attribuer à MITRE ce qui ne l'est pas

Erreurs fréquentes, à ne pas reproduire dans un livrable :

| Référentiel | Vraie maison |
| --- | --- |
| **CVSS** (score de gravité d'une vulnérabilité) | **FIRST**, pas MITRE |
| **NVD** (base enrichie de vulnérabilités) | **NIST** — il enrichit les CVE, mais c'est une autre organisation |
| **STIX / TAXII** (formats d'échange de renseignement) | né chez MITRE, passé à **OASIS** |
| **OWASP** (Top 10, ASVS…) | Fondation OWASP, indépendante |

## Comment citer

Comme toute source du dossier : l'**identifiant natif** (`Txxxx`, `CAPEC-xx`,
`CWE-xx`, `CVE-xxxx-xxxxx`), l'URL directe, la **date de consultation** et la
**version** de la base (ATT&CK, CWE et CAPEC sont versionnées). Une technique citée
dans un mode opératoire renvoie à sa fiche ; elle ne se paraphrase pas de mémoire.
