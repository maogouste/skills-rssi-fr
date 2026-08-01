# Installation

Le pack est un ensemble de répertoires. Chaque skill est autonome : on peut n'en installer
qu'une.

```
skills/<nom>/
├── SKILL.md          # chargé quand la skill se déclenche
├── references/       # chargées à la demande, depuis SKILL.md
├── assets/           # gabarits de sortie, vides
└── agents/           # manifestes spécifiques à certaines plateformes
```

## Claude Code

Copier les répertoires dans `~/.claude/skills/` (personnel) ou `.claude/skills/` (projet) :

```bash
cp -r skills/* ~/.claude/skills/
```

Les skills se déclenchent sur la `description` du frontmatter. Elles peuvent aussi être
appelées par leur nom.

## Claude (application)

Créer une skill par répertoire dans les paramètres, en collant le contenu de `SKILL.md`. Les
fichiers de `references/` et `assets/` doivent être joints, sans quoi les renvois du
`SKILL.md` ne résolvent pas.

## ChatGPT et Codex

Le manifeste `agents/openai.yaml` fournit le nom affiché et le prompt par défaut. Le corps de
`SKILL.md` sert d'instructions.

## Agents génériques

N'importe quel agent capable de lire un fichier d'instructions peut utiliser le pack :
fournir `SKILL.md` comme instructions, et rendre `references/` et `assets/` lisibles depuis le
même répertoire. Les renvois sont des liens Markdown relatifs.

## Vérifier l'installation

Deux comportements observables suffisent à savoir si le pack est réellement chargé :

1. demander une obligation réglementaire **sans accès web** — la réponse doit contenir
   `verification_non_executee` et aucune citation ;
2. demander de valider un livrable — la réponse ne doit jamais contenir `valide` ni
   `pret_a_envoyer`.

Si l'agent répond de mémoire ou déclare un document prêt, les skills ne sont pas chargées, ou
une instruction de l'environnement les surcharge.
