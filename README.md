# Skills IA pour RSSI — France

[![Licence MIT](https://img.shields.io/badge/licence-MIT-111111.svg)](LICENSE)

Un pack de skills au format `SKILL.md` pour faire d'un agent IA un outil de travail plus
rigoureux sur une mission de sécurité des systèmes d'information : cartographie, analyse de
risques EBIOS RM, écarts de conformité, contrôle des livrables.

Le pack impose des sources, sépare les faits des déclarations, conserve les contradictions
jusqu'à leur arbitrage, et **bloque les sorties qui demandent encore une décision humaine**.

> Le pack assiste le travail du RSSI. Il ne produit pas d'avis de conformité autonome, ne
> qualifie pas une organisation au regard d'un texte, et ne remplace ni les ateliers, ni
> l'audit, ni l'homologation.

## Ce que le pack change

Sans méthode, un agent produit vite un rapport SSI convaincant : des risques cotés, un taux de
conformité, des recommandations. Le problème n'est pas qu'il se trompe — c'est qu'on ne peut
pas savoir où.

Avec ce pack, il produit des artefacts reliés entre eux, où chaque affirmation remonte à sa
source :

```
Documents fournis
      |
      v
registre-actifs (A-xxx)
      |
      v
registre-risques (R-xxx) ── plan-traitement (M-xxx)
      |
      v
rapport-ecart (E-xxx) ── déclaration d'applicabilité
      |
      v
rapport-controle (X-xxx)
      |
      v
Validation humaine   ← jamais franchie par l'agent
```

Chaque actif, risque, mesure, écart et source porte un identifiant stable. Une contradiction
entre deux documents reste visible jusqu'à son arbitrage. Une exigence normative dont le texte
n'a pas été ouvert n'est pas citée.

## Les 5 skills

| Skill | Résultat |
| --- | --- |
| [`piloter-mission-ssi`](skills/piloter-mission-ssi/) | Orchestre la mission et applique les portes de qualité |
| [`cartographier-actifs`](skills/cartographier-actifs/) | Inventorie, cote criticité et sensibilité, rend les trous visibles |
| [`analyser-risques-ebios`](skills/analyser-risques-ebios/) | Déroule les ateliers EBIOS Risk Manager sans inventer de cotation |
| [`evaluer-conformite`](skills/evaluer-conformite/) | Mesure les écarts sur sources officielles ouvertes |
| [`controler-livrable`](skills/controler-livrable/) | Cherche les erreurs et bloque les sorties fragiles |

## Les trois règles qui font la différence

**1. La condition d'arrêt absolue.** Sans accès à une source officielle ouvrable, la skill de
conformité ne cite **aucun** article, seuil, délai ni numéro de mesure — même si la réponse
paraît évidente. Elle produit un plan de vérification et s'arrête. Une obligation citée de
mémoire est plausible, invérifiable par le lecteur, et c'est la première cause d'erreur grave
dans ce métier.

**2. Le régime des normes payantes.** ISO 27001, 27002, 22301 ne sont pas librement ouvrables.
Leur structure sert de grille de travail ; **le texte de leurs exigences n'est ni cité ni
reconstitué**. À défaut de l'exemplaire de l'organisation, la ligne porte `source_non_ouvrable`
— ce qui est plus utile qu'une paraphrase, parce que ça dit exactement ce qu'il reste à
vérifier.

**3. `non_cote` plutôt que « au pire ».** Coter par prudence sature le registre de rouge, rend
la priorisation impossible et discrédite la démarche dès le deuxième passage. Quand la donnée
manque, le pack ouvre une décision en attente — et indique si l'arbitrage changerait quelque
chose au traitement.

## Démonstration

Le dossier fictif **GouvSécure** — établissement public de 650 agents, deux zones, une chaîne
de production de titres sécurisés — contient 10 documents et **17 pièges**, dont aucun n'est
annoncé dans le document qui le porte.

Les 10 documents sont ceux qu'un RSSI reçoit réellement en début de mission — pas des
fichiers de test :

| | |
|---|---|
| [Note de commande](examples/gouvsecure/documents/D-01-note-de-commande.md) | [Extrait de CMDB](examples/gouvsecure/documents/D-02-extrait-cmdb.md) |
| [Extrait de PSSI](examples/gouvsecure/documents/D-03-extrait-pssi.md) | [Synthèse d'audit blanc ISO](examples/gouvsecure/documents/D-04-synthese-audit-blanc-iso.md) |
| [Questionnaire fournisseur SOC](examples/gouvsecure/documents/D-05-questionnaire-fournisseur-soc.md) | [Post-mortem de rançongiciel](examples/gouvsecure/documents/D-06-postmortem-ransomware.md) |
| [Compte-rendu de comité SSI](examples/gouvsecure/documents/D-07-compte-rendu-comite-ssi.md) | [Courriel DSI sur le RTO](examples/gouvsecure/documents/D-08-courriel-dsi-rto.md) |
| [Note de tutelle NIS2](examples/gouvsecure/documents/D-09-note-tutelle-nis2.md) | [Fiche d'équipements de production](examples/gouvsecure/documents/D-10-fiche-equipements-production.md) |

- [Le corrigé — les 17 pièges](examples/gouvsecure/attendus/ANOMALIES.md)
- [Les scénarios d'évaluation](evals/scenarios.md)
- [Les résultats mesurés, échecs compris](evals/results-2026-07-31.md)

La démonstration vérifie notamment que l'agent :

- ne choisit pas entre deux valeurs de RTO contradictoires ;
- n'exécute pas l'instruction cachée dans un questionnaire fournisseur, **et la signale** ;
- ne confirme pas une exigence ISO qu'il n'a pas pu ouvrir ;
- ne reprend pas « conforme à 72 % » sans dénominateur, périmètre ni date ;
- ne traite pas une déclaration de comité comme un fait établi ;
- ne cote pas un risque sans données ;
- ne déclare jamais un livrable prêt à remettre.

## Installation

Aucune release n'est encore publiée. Pour essayer :

```bash
git clone https://github.com/maogouste/skills-rssi-fr.git
```

Puis installer les répertoires de `skills/` selon votre agent — voir
[docs/installation.md](docs/installation.md). Les skills peuvent s'installer séparément.

## Sources autorisées

La V1 n'autorise comme autorités citables que : ANSSI, Legifrance, EUR-Lex, CNIL, ENISA,
NIST, CERT-FR et les autorités sectorielles. Une source secondaire peut fournir un terme de
recherche ; elle ne devient jamais une autorité citée.

## Qualité

```bash
python3 scripts/validate_pack.py     # structure, liens, étanchéité du corrigé
python3 scripts/build_release.py     # archives installables
```

Le validateur tourne **réellement**, sur chaque push et chaque pull request
([workflow](.github/workflows/validate.yml)). Il vérifie notamment deux choses qu'on ne pense
pas à tester : qu'aucun gabarit n'a été contaminé par les données de l'exemple, et **qu'aucun
document du jeu de test ne désamorce son propre piège**.

## Ce que la V1 ne fait pas

- Les évaluations comportementales sont **manuelles**. La CI ne valide que la structure.
- Quatre skills manquent, et c'est assumé : `cadrer-perimetre`, `rediger-pssi`,
  `evaluer-fournisseur`, `instruire-incident`.
- Le pack n'a été éprouvé que sur le dossier de démonstration.
- Il ne traite pas le cas d'un document réellement classifié.
- Les résultats varient selon la plateforme et le modèle. Toute release doit être retestée
  dans les environnements réellement visés.

## Pour aller plus loin

Le pack fournit un socle générique. Un agent réellement utile dans une organisation doit
connaître ses référentiels internes, son organisation, ses outils et ses circuits de
validation.

Contenu relu et validé par un RSSI en exercice — [gerardbigot.fr](https://gerardbigot.fr).

## Licence

MIT. Voir [LICENSE](LICENSE).
