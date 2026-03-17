#!/usr/bin/env python3
"""Outil CLI pour renommer des fichiers en lot selon un modèle."""

from __future__ import annotations

import argparse
import pathlib
import sys
import uuid
from dataclasses import dataclass


@dataclass(frozen=True)
class RenameOperation:
    source: pathlib.Path
    target: pathlib.Path


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description=(
            "Renomme des fichiers en lot avec un modèle. "
            "Exemple: --template 'photo{n}' pour produire photo1.jpg, photo2.jpg, ..."
        )
    )
    parser.add_argument(
        "directory",
        type=pathlib.Path,
        help="Dossier contenant les fichiers à renommer.",
    )
    parser.add_argument(
        "--match",
        default="*",
        help="Motif glob pour filtrer les fichiers (défaut: '*').",
    )
    parser.add_argument(
        "--template",
        required=True,
        help=(
            "Modèle du nom sans extension. "
            "Le placeholder '{n}' sera remplacé par l'index (ex: 'photo{n}')."
        ),
    )
    parser.add_argument(
        "--start",
        type=int,
        default=1,
        help="Valeur de départ de l'index (défaut: 1).",
    )
    parser.add_argument(
        "--padding",
        type=int,
        default=0,
        help="Nombre de zéros à gauche pour l'index (défaut: 0).",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Affiche les renommages sans modifier de fichiers.",
    )
    parser.add_argument(
        "--reverse",
        action="store_true",
        help="Trie les fichiers en ordre inverse avant renommage.",
    )
    return parser.parse_args()


def collect_files(directory: pathlib.Path, pattern: str, reverse: bool) -> list[pathlib.Path]:
    if not directory.exists() or not directory.is_dir():
        raise ValueError(f"Le dossier '{directory}' est introuvable ou invalide.")

    files = [path for path in directory.glob(pattern) if path.is_file()]
    files.sort(reverse=reverse)

    if not files:
        raise ValueError("Aucun fichier correspondant au motif fourni.")
    return files


def build_operations(
    files: list[pathlib.Path],
    template: str,
    start: int,
    padding: int,
) -> list[RenameOperation]:
    if "{n}" not in template:
        raise ValueError("Le modèle --template doit contenir le placeholder '{n}'.")

    operations: list[RenameOperation] = []
    targets: set[pathlib.Path] = set()

    for offset, source in enumerate(files):
        n = start + offset
        index = f"{n:0{padding}d}" if padding > 0 else str(n)
        stem = template.replace("{n}", index)
        target = source.with_name(f"{stem}{source.suffix}")

        if target in targets:
            raise ValueError(f"Conflit de cible détecté: {target.name}")
        targets.add(target)
        operations.append(RenameOperation(source=source, target=target))

    return operations


def execute_operations(operations: list[RenameOperation], dry_run: bool) -> None:
    if dry_run:
        for op in operations:
            print(f"[DRY-RUN] {op.source.name} -> {op.target.name}")
        return

    temporary_moves: list[tuple[RenameOperation, pathlib.Path]] = []
    for op in operations:
        temp_target = op.source.with_name(f".__tmp_rename_{uuid.uuid4().hex}__")
        op.source.rename(temp_target)
        temporary_moves.append((op, temp_target))

    for original_op, temp_source in temporary_moves:
        temp_source.rename(original_op.target)
        print(f"{original_op.source.name} -> {original_op.target.name}")


def main() -> int:
    args = parse_args()

    try:
        files = collect_files(args.directory, args.match, args.reverse)
        operations = build_operations(files, args.template, args.start, args.padding)
        execute_operations(operations, args.dry_run)
    except ValueError as exc:
        print(f"Erreur: {exc}", file=sys.stderr)
        return 1

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
