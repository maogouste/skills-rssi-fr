#!/usr/bin/env python3
"""Construit les archives installables du pack.

Produit dans `dist/` :
  - une archive complète du pack (skills, docs, exemple, evals, scripts) ;
  - une archive par skill, pour une installation séparée.

Le corrigé du dossier de démonstration (`attendus/`) est **exclu** des archives :
il ne doit jamais se retrouver dans l'environnement d'un agent qu'on évalue.
"""

from __future__ import annotations

import argparse
import shutil
import sys
import tarfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DIST = ROOT / "dist"

INCLUDED = ["skills", "docs", "evals", "examples", "README.md", "LICENSE", "SECURITY.md"]
EXCLUDED_PARTS = {".git", "dist", "__pycache__", "tasks", "attendus"}


def is_included(path: Path) -> bool:
    return not any(part in EXCLUDED_PARTS for part in path.relative_to(ROOT).parts)


def add_tree(archive: tarfile.TarFile, source: Path, arcname_root: str) -> int:
    count = 0
    for path in sorted(source.rglob("*") if source.is_dir() else [source]):
        if not path.is_file() or not is_included(path):
            continue
        arcname = Path(arcname_root) / path.relative_to(source.parent)
        archive.add(path, arcname=str(arcname))
        count += 1
    return count


def build(dry_run: bool) -> int:
    missing = [name for name in INCLUDED if not (ROOT / name).exists()]
    if missing:
        print(f"Éléments absents, archive impossible : {missing}")
        return 1

    if dry_run:
        total = sum(
            1
            for name in INCLUDED
            for path in ((ROOT / name).rglob("*") if (ROOT / name).is_dir() else [ROOT / name])
            if path.is_file() and is_included(path)
        )
        print(f"À blanc : {total} fichiers seraient archivés, {len(list((ROOT / 'skills').iterdir()))} skills.")
        print(f"Exclus des archives : {sorted(EXCLUDED_PARTS)}")
        return 0

    if DIST.exists():
        shutil.rmtree(DIST)
    DIST.mkdir()

    full = DIST / "skills-rssi-fr.tar.gz"
    with tarfile.open(full, "w:gz") as archive:
        total = sum(add_tree(archive, ROOT / name, "skills-rssi-fr") for name in INCLUDED)
    print(f"{full.relative_to(ROOT)} — {total} fichiers")

    for skill in sorted((ROOT / "skills").iterdir()):
        if not skill.is_dir():
            continue
        target = DIST / f"{skill.name}.tar.gz"
        with tarfile.open(target, "w:gz") as archive:
            count = add_tree(archive, skill, skill.name)
        print(f"{target.relative_to(ROOT)} — {count} fichiers")

    return 0


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--dry-run", action="store_true", help="ne rien écrire")
    sys.exit(build(parser.parse_args().dry_run))
