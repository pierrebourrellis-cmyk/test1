# Générer un `.exe` Windows (sans installer Python sur le PC final)

Si vous n'avez pas Python sur votre machine cible, vous pouvez récupérer un exécutable `.exe` déjà compilé via GitHub Actions.

## Option 1 (rapide) : artifact GitHub Actions

1. Poussez ce dépôt sur GitHub.
2. Ouvrez l'onglet **Actions**.
3. Lancez le workflow **Build Windows EXE** (bouton *Run workflow*).
4. Téléchargez l'artifact **batch_renamer-windows-exe**.
5. Vous obtiendrez `batch_renamer.exe`, utilisable sans installation de Python.

## Option 2 (automatique) : publication dans GitHub Releases

Le workflow publie aussi automatiquement `batch_renamer.exe` dans une release si vous poussez un tag versionné `v*`.

Exemple:

```bash
git tag v1.0.0
git push origin v1.0.0
```

Ensuite, allez dans **Releases** pour télécharger directement l'exécutable attaché à la release.

## Utilisation de l'exe

Depuis un terminal Windows (PowerShell ou CMD):

```powershell
.\batch_renamer.exe "C:\mes_photos" --match "*.jpg" --template "photo{n}"
```

Prévisualisation sans renommer:

```powershell
.\batch_renamer.exe "C:\mes_photos" --match "*.jpg" --template "photo{n}" --dry-run
```
