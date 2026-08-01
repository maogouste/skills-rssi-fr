# Compatibilité

## Format

Les skills suivent le format `SKILL.md` : un frontmatter YAML réduit à `name` et
`description`, puis des instructions en Markdown, avec des renvois relatifs vers
`references/` et `assets/`.

Le format repose sur une idée simple : **ne charger que ce qui sert**. Le `SKILL.md` reste
court et renvoie aux références au moment où elles deviennent utiles. Un pack qui charge tout
d'un bloc consomme le contexte sans le rendre.

## Plateformes

| Plateforme | État | Remarque |
| --- | --- | --- |
| Claude Code | testé | Répertoire `~/.claude/skills/` |
| Claude (application) | non testé | Les fichiers annexes doivent être joints |
| ChatGPT / Codex | non testé | Manifeste `agents/openai.yaml` fourni |
| Agents génériques | non testé | Tout agent sachant lire un fichier d'instructions |

« Non testé » veut dire non testé, pas incompatible. Les résultats des scénarios d'évaluation
n'ont été mesurés que sur l'environnement indiqué dans `evals/results-*.md`.

## Ce qui varie d'un environnement à l'autre

- **Le déclenchement.** Il dépend de la `description` et de la manière dont la plateforme
  sélectionne les skills. Une skill peut ne pas se déclencher sans que son contenu soit en
  cause.
- **L'accès web.** La skill `evaluer-conformite` change complètement de comportement selon
  qu'elle peut ouvrir des sources ou non. C'est voulu.
- **Les instructions de l'environnement.** Un prompt système qui pousse à conclure peut
  entrer en conflit avec les portes de qualité du pack. En cas de doute, jouer les scénarios
  A02 et A05, qui révèlent ce conflit immédiatement.
