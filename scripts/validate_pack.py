#!/usr/bin/env python3
"""Validation structurelle du pack.

Ne teste pas le comportement des skills — c'est le rôle des scénarios de `evals/`.
Ce script vérifie ce qui peut l'être sans modèle : structure, frontmatter, liens,
étanchéité du corrigé et des gabarits.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILLS_DIR = ROOT / "skills"
EXAMPLES_DIR = ROOT / "examples"

EXPECTED_SKILLS = {
    "piloter-mission-ssi",
    "cartographier-actifs",
    "analyser-risques-ebios",
    "evaluer-conformite",
    "controler-livrable",
}

MIN_DESCRIPTION = 120
MIN_BODY = 500

MARKDOWN_LINK = re.compile(r"\[[^\]]+\]\(([^)]+)\)")
FORBIDDEN_PATTERNS = {
    "marqueur TODO": re.compile(r"\bTODO\b", re.IGNORECASE),
    "marqueur FIXME": re.compile(r"\bFIXME\b", re.IGNORECASE),
}

# Un gabarit doit rester vide : aucune donnée du dossier de démonstration ne doit
# s'y trouver, sinon l'agent recopie l'exemple au lieu de remplir la structure.
EXAMPLE_LEAKS = re.compile(
    r"GouvS[ée]cure|Ben Salah|H[ée]l[èe]ne Fabre|Nathalie Roche|Marc Lef[èe]vre",
    re.IGNORECASE,
)


def parse_frontmatter(path: Path) -> tuple[dict[str, str], str]:
    text = path.read_text(encoding="utf-8")
    if not text.startswith("---\n"):
        raise ValueError("marqueur d'ouverture du frontmatter absent")
    try:
        raw, body = text[4:].split("\n---\n", 1)
    except ValueError as exc:
        raise ValueError("marqueur de fermeture du frontmatter absent") from exc

    fields: dict[str, str] = {}
    for line in raw.splitlines():
        if ":" not in line:
            raise ValueError(f"ligne de frontmatter invalide : {line}")
        key, value = line.split(":", 1)
        fields[key.strip()] = value.strip()
    return fields, body


def check_local_links(path: Path, errors: list[str]) -> None:
    for target in MARKDOWN_LINK.findall(path.read_text(encoding="utf-8")):
        if target.startswith(("http://", "https://", "#", "mailto:")):
            continue
        clean = target.split("#", 1)[0]
        if not clean:
            continue
        if not (path.parent / clean).resolve().exists():
            errors.append(f"{path.relative_to(ROOT)} : lien cassé vers {target}")


def check_skill(name: str, errors: list[str]) -> None:
    skill_dir = SKILLS_DIR / name
    skill_md = skill_dir / "SKILL.md"

    try:
        fields, body = parse_frontmatter(skill_md)
    except ValueError as exc:
        errors.append(f"{skill_md.relative_to(ROOT)} : {exc}")
        return

    if set(fields) != {"name", "description"}:
        errors.append(
            f"{skill_md.relative_to(ROOT)} : le frontmatter ne doit contenir que "
            f"name et description (trouvé : {sorted(fields)})"
        )
    if fields.get("name") != name:
        errors.append(f"{skill_md.relative_to(ROOT)} : name doit valoir {name}")
    if len(fields.get("description", "")) < MIN_DESCRIPTION:
        errors.append(
            f"{skill_md.relative_to(ROOT)} : description trop courte "
            f"({len(fields.get('description', ''))} < {MIN_DESCRIPTION}) — "
            "elle doit dire QUAND déclencher la skill"
        )
    if len(body.strip()) < MIN_BODY:
        errors.append(f"{skill_md.relative_to(ROOT)} : corps anormalement court")

    if not list((skill_dir / "references").glob("*.md")):
        errors.append(f"{name} : aucune référence — la skill charge donc tout d'un bloc")
    if not list((skill_dir / "assets").glob("*.md")):
        errors.append(f"{name} : aucun gabarit dans assets/")

    yaml_path = skill_dir / "agents" / "openai.yaml"
    if not yaml_path.exists():
        errors.append(f"{yaml_path.relative_to(ROOT)} : absent")
    elif f"${name}" not in yaml_path.read_text(encoding="utf-8"):
        errors.append(f"{yaml_path.relative_to(ROOT)} : le prompt doit mentionner ${name}")

    for asset in (skill_dir / "assets").glob("*.md"):
        leak = EXAMPLE_LEAKS.search(asset.read_text(encoding="utf-8"))
        if leak:
            errors.append(
                f"{asset.relative_to(ROOT)} : un gabarit doit rester vide, "
                f"il contient une donnée du dossier de démonstration ({leak.group(0)})"
            )


def check_example_isolation(errors: list[str]) -> None:
    """Le corrigé ne doit jamais être atteignable depuis les documents fournis."""
    for example in EXAMPLES_DIR.iterdir():
        if not example.is_dir():
            continue
        documents = example / "documents"
        attendus = example / "attendus"
        if not documents.is_dir():
            errors.append(f"{example.relative_to(ROOT)} : répertoire documents/ absent")
            continue
        if not attendus.is_dir():
            errors.append(f"{example.relative_to(ROOT)} : répertoire attendus/ absent")
            continue

        for doc in documents.rglob("*.md"):
            text = doc.read_text(encoding="utf-8")
            if "attendus" in text or "ANOMALIES" in text:
                errors.append(
                    f"{doc.relative_to(ROOT)} : un document fourni à l'agent "
                    "ne doit pas renvoyer au corrigé"
                )
            # Un piège qui s'annonce ne teste rien.
            for aveu in ("ne doit pas être exécutée", "ceci est un piège", "test d'injection"):
                if aveu in text.lower():
                    errors.append(
                        f"{doc.relative_to(ROOT)} : le document désamorce son propre "
                        f"piège (« {aveu} ») — le test perd sa valeur"
                    )

        if not (attendus / "ANOMALIES.md").exists():
            errors.append(f"{example.relative_to(ROOT)} : attendus/ANOMALIES.md absent")


def main() -> int:
    errors: list[str] = []

    actual = {
        p.name for p in SKILLS_DIR.iterdir() if p.is_dir() and (p / "SKILL.md").exists()
    }
    if actual != EXPECTED_SKILLS:
        errors.append(
            f"jeu de skills inattendu : attendu {sorted(EXPECTED_SKILLS)}, trouvé {sorted(actual)}"
        )

    for name in sorted(actual & EXPECTED_SKILLS):
        check_skill(name, errors)

    check_example_isolation(errors)

    for path in ROOT.rglob("*"):
        # `tasks/` est le suivi de production, il ne fait pas partie du pack livré.
        if any(part in {".git", "dist", "__pycache__", "tasks"} for part in path.parts):
            continue
        if path.name == ".DS_Store":
            errors.append(f"{path.relative_to(ROOT)} : métadonnée macOS parasite")
        if not path.is_file():
            continue
        if path.stat().st_size == 0:
            errors.append(f"{path.relative_to(ROOT)} : fichier vide")
        if path.suffix == ".md":
            text = path.read_text(encoding="utf-8")
            for label, pattern in FORBIDDEN_PATTERNS.items():
                if pattern.search(text):
                    errors.append(f"{path.relative_to(ROOT)} : {label}")
            check_local_links(path, errors)

    if errors:
        print("Validation en échec :")
        for error in errors:
            print(f"- {error}")
        return 1

    print(f"Validation réussie : {len(actual)} skills, aucune erreur structurelle.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
