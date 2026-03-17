# Batch Renamer

Petit outil en ligne de commande pour renommer des fichiers en lot selon un modèle.

## Exemple principal

Renommer 20 photos en `photo1.jpg`, `photo2.jpg`, ..., `photo20.jpg`:

```bash
python3 batch_renamer.py ./photos --match "*.jpg" --template "photo{n}"
```

## Options utiles

- `--start` : index de départ (ex: `--start 10` donne `photo10`, `photo11`, ...)
- `--padding` : zéros à gauche (ex: `--padding 3` donne `photo001`, `photo002`, ...)
- `--reverse` : inverse l'ordre de traitement
- `--dry-run` : affiche le plan de renommage sans toucher aux fichiers

## Exemples

Prévisualiser avant exécution:

```bash
python3 batch_renamer.py ./photos --match "*.jpg" --template "photo{n}" --dry-run
```

Créer des noms avec zéros:

```bash
python3 batch_renamer.py ./photos --match "*.png" --template "vacances_{n}" --padding 2
```

## Notes

- Le modèle `--template` doit contenir `{n}`.
- L'extension d'origine est conservée (`.jpg`, `.png`, etc.).
- Le script gère les collisions en utilisant un renommage temporaire en deux étapes.


## Générer un .exe Windows

Si vous n'avez pas Python sur votre machine, suivez le guide `BUILD_EXE_WINDOWS.md`.
Un workflow GitHub Actions (`.github/workflows/build-windows-exe.yml`) est inclus pour compiler `batch_renamer.exe` automatiquement sur Windows, et le publier dans GitHub Releases lors d'un tag `v*`.
