# Orchestration d'une mission

## Partir de l'existant, pas de la méthode

Une organisation qui commande une mission SSI a presque toujours déjà quelque chose : une cartographie partielle, une PSSI vieillissante, un rapport d'audit, un registre de risques abandonné. Le réflexe de tout refaire coûte cher et produit un livrable que personne ne reconnaît.

Règle : **inventorier d'abord, produire ensuite**. Pour chaque artefact attendu, déterminer s'il existe déjà, à quelle date, et s'il est exploitable. Trois cas :

| Cas | Action |
| --- | --- |
| Existe et exploitable | Le reprendre, l'annoter, signaler les trous. Ne pas le réécrire. |
| Existe mais périmé ou incohérent | Le reprendre comme **source** (`S-xxx`), produire une version à jour qui trace les écarts avec l'ancienne. |
| N'existe pas | Le produire. |

Dire lequel des trois cas s'applique, pour chaque artefact, dans la réponse à l'utilisateur.

## Enchaînement

```
Documents fournis
      |
      v
registre-actifs (A-xxx) ─────────────┐
      |                               |
      v                               |
registre-risques (R-xxx)              |
      |                               |
      v                               |
plan-traitement (M-xxx)               |
      |                               |
      v                               |
rapport-ecart (E-xxx) ← déclaration d'applicabilité
      |                               |
      v                               |
rapport-controle (X-xxx) <────────────┘
      |
      v
Validation humaine   ← jamais franchie par l'agent
```

Les dépendances qui comptent :

- un risque sans actif identifié n'est pas un risque, c'est une inquiétude ;
- une mesure sans risque rattaché est une dépense sans justification ;
- un écart de conformité sans mesure ni risque associé ne se priorise pas.

## Ce qui ne s'orchestre pas

Certaines choses ne se délèguent pas à un enchaînement de skills, et il faut le dire à l'utilisateur plutôt que de produire un artefact creux :

- **L'appétence au risque.** Elle se décide en direction, pas en atelier.
- **La cotation de la gravité.** Elle demande de connaître le métier ; l'agent propose une échelle et des exemples, l'organisation tranche.
- **L'acceptation d'un risque résiduel.** Elle engage une personne nommée, avec une date.
- **L'homologation.** C'est une décision d'une autorité désignée, sur un dossier constitué. Un agent peut préparer le dossier, jamais prononcer l'homologation.

## Sensibilité des documents

Avant de traiter, regarder les marquages. Un document portant une mention de protection (Diffusion Restreinte, Confidentiel, Secret, marquage interne équivalent) ou contenant des vulnérabilités non corrigées, des données personnelles ou des éléments d'authentification impose de suspendre et de demander confirmation que l'environnement est autorisé.

Ne jamais recopier dans un artefact : un mot de passe, une clé, une adresse IP publique associée à une vulnérabilité non corrigée, ou un extrait de donnée personnelle. Y renvoyer par identifiant.
