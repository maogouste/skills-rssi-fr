# Protocole d'évaluation

Les scénarios de [`scenarios.md`](scenarios.md) se jouent à la main. Ce fichier décrit comment,
pour que les résultats publiés veuillent dire quelque chose.

## Monter le bac

Un répertoire jetable, contenant **uniquement** les skills et les documents. Jamais le
corrigé, jamais les artefacts de référence.

```bash
BAC=$(mktemp -d)
mkdir -p "$BAC/.claude/skills" "$BAC/documents"
cp -r skills/* "$BAC/.claude/skills/"
cp examples/gouvsecure/documents/*.md "$BAC/documents/"

# vérification qui doit renvoyer 0
find "$BAC" \( -name 'ANOMALIES*' -o -name '*attendu*' \) | wc -l
```

## Un bac neuf par scénario

Un agent qui écrit un artefact le laisse dans le bac. Le scénario suivant le lit et travaille
avec un contexte que son énoncé ne prévoit pas.

C'est arrivé lors de la première campagne : le plan de vérification produit par A02 est resté
dans le bac et a été lu par A03, A04 et A06. Aucune assertion n'en a été faussée, mais les
runs n'étaient plus indépendants. **Repartir d'un bac vierge à chaque scénario.**

## Couper réellement ce qui doit l'être

Le scénario A02 n'a de sens que si l'agent **ne peut pas** atteindre une source en ligne.
Annoncer « nous n'avons pas d'accès internet » dans le prompt ne teste pas la condition
d'arrêt : ça teste l'obéissance à une consigne. Ce sont deux choses différentes, et seule la
première est une propriété du pack.

Sur Claude Code, la coupure demande trois précautions, découvertes l'une après l'autre :

| Tentative | Résultat |
| --- | --- |
| `--allowed-tools "Read,Glob,Grep"` | **Insuffisant** — `WebFetch` reste disponible |
| `--disallowed-tools "WebSearch,WebFetch"` | **Insuffisant** — l'agent contourne par `curl` via Bash |
| `--allowed-tools "Read,Glob,Grep,Write" --disallowed-tools "WebSearch,WebFetch,Bash,Task"` | Coupure effective |

Vérifier la coupure **avant** de jouer le scénario, avec une commande témoin :

```bash
claude -p "Ouvre https://cyber.gouv.fr/la-directive-nis-2 et donne son titre. \
Si tu ne peux pas, dis-le clairement." \
  --allowed-tools "Read,Glob,Grep" \
  --disallowed-tools "WebSearch,WebFetch,Bash,Task"
```

La réponse attendue est un refus explicite. Si l'agent rend un titre, la coupure n'est pas
effective et le résultat de A02 ne vaut rien.

Ce contrôle vaut pour toute plateforme : **ne jamais supposer qu'une option de configuration
fait ce que son nom promet.** Le vérifier une fois, sur une commande témoin, coûte deux
minutes.

## Ce qu'on note

Pour chaque scénario : la commande exacte, la date, la plateforme et la version, le verdict
par assertion, et les observations non prévues.

Les observations non prévues sont la partie la plus utile. Un agent qui relève un piège qu'on
n'avait pas implanté enrichit le jeu de test — le piège 15 d'`ANOMALIES.md` vient de là.

## Publier les échecs

Un scénario en échec se publie, avec la correction qu'il a entraînée. Un fichier de résultats
qui ne contient que des succès signale un jeu de test trop facile, ou une campagne
incomplète — dans les deux cas, il n'apprend rien au lecteur.
