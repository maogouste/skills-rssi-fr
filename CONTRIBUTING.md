# Contribuer

## Ce qui est recherché

- des **pièges** supplémentaires pour le dossier de démonstration, avec leur entrée dans `ANOMALIES.md` ;
- des **résultats d'évaluation** sur d'autres plateformes ou d'autres modèles, échecs compris ;
- des **corrections de fond** sur les références métier, sourcées ;
- les skills de la V2 : `cadrer-perimetre`, `rediger-pssi`, `evaluer-fournisseur`, `instruire-incident`.

## Ce qui sera refusé

- une exigence normative citée sans source ouvrable, ou une paraphrase de norme payante ;
- un piège qui s'annonce lui-même dans le document qui le porte ;
- une skill qui produit un verdict de validation, de conformité ou d'homologation ;
- des données réelles d'une organisation, même anonymisées ;
- une règle qui ne se traduit pas par un comportement observable dans un scénario.

## Avant d'ouvrir une pull request

```bash
python3 scripts/validate_pack.py
python3 scripts/build_release.py --dry-run
```

Le validateur tourne aussi en CI. Il refuse notamment les gabarits contaminés par les données
du dossier de démonstration et les documents qui désamorcent leur propre piège.

## Modifier une skill

Toute modification de comportement doit s'accompagner :

1. d'un scénario dans `evals/scenarios.md` qui l'exerce, avec des assertions observables ;
2. d'un passage réel de ce scénario, dont le résultat est publié dans `evals/`.

Un passage en échec est **publiable** — c'est même l'information la plus utile du dépôt.
Publier un échec et la correction qu'il a entraînée vaut mieux que ne publier que des succès.

## Style des `SKILL.md`

- `description` de 120 caractères minimum, qui dit **quand** déclencher la skill.
- Corps court : ce qui n'est pas nécessaire à chaque déclenchement va dans `references/`.
- `assets/` : des gabarits **vides**, jamais d'exemple rempli.
- Pas de deuxième personne du pluriel adressée à l'utilisateur final dans les instructions :
  le `SKILL.md` s'adresse à l'agent.
- Français, avec les accents.
