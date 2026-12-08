# Chapitre 38 — Supprimer des fichiers et des dossiers

## Objectifs

- Supprimer un fichier avec `os` ou `pathlib`.
- Supprimer un dossier vide ou son contenu.
- Éviter les suppressions accidentelles.
- Gérer les erreurs de permission et les fichiers absents.

---

## 1. Supprimer un fichier avec `os`

```python
import os

os.remove("notes.txt")
```

`os.remove` et `os.unlink` sont équivalents. Si le fichier n'existe pas, une
`FileNotFoundError` est levée.

```python
import os

try:
    os.remove("absent.txt")
except FileNotFoundError:
    print("déjà absent")
```

**Sortie attendue**

```text
déjà absent
```

## 2. Supprimer avec `pathlib`

```python
from pathlib import Path

Path("notes.txt").unlink()
```

Pour ignorer l'absence :

```python
Path("notes.txt").unlink(missing_ok=True)
```

`missing_ok=True` évite l'exception si le fichier n'existe pas.

## 3. Supprimer un dossier vide

```python
from pathlib import Path

Path("dossier_vide").rmdir()
```

`rmdir` échoue si le dossier contient des fichiers (`OSError`).

Avec `os` :

```python
import os

os.rmdir("dossier_vide")
```

## 4. Supprimer un dossier et son contenu

Utilisez `shutil.rmtree` avec prudence.

```python
import shutil

shutil.rmtree("dossier")
```

Cette opération est **irréversible** et supprime tout le contenu. Vérifiez le
chemin avant.

```python
import shutil
from pathlib import Path

cible = Path("dossier")

if cible.is_dir():
    shutil.rmtree(cible)
```

## 5. Vérifier avant de supprimer

```python
from pathlib import Path

p = Path("notes.txt")

if p.is_file():
    p.unlink()
    print("fichier supprimé")
else:
    print("fichier absent")
```

**Sortie attendue**

```text
fichier supprimé
```

`is_file` et `is_dir` distinguent les types.

## 6. Permissions

```python
from pathlib import Path

try:
    Path("protege.txt").unlink()
except PermissionError:
    print("suppression refusée")
```

Sous Linux, un fichier en lecture seule dans un dossier non modifiable lève
`PermissionError`. Ne contournez pas les permissions sans raison.

## 7. Suppression sécurisée

Quelques règles :

1. Construisez le chemin à partir d'une racine connue.
2. Refusez les chemins vides ou `/`.
3. Vérifiez `is_dir` / `is_file`.
4. Affichez le chemin avant `rmtree`.
5. Préférez déplacer vers une corbeille pour les données importantes.

```python
from pathlib import Path

def supprimer_fichier(chemin):
    p = Path(chemin).resolve()
    if p == Path("/") or len(p.parts) < 3:
        raise ValueError("chemin refusé")
    if p.is_file():
        p.unlink()
```

Ce garde-fou est volontairement simple ; adaptez-le à votre contexte.

## 8. Fichiers temporaires

`tempfile` crée des fichiers et dossiers temporaires, supprimés proprement.

```python
import tempfile
from pathlib import Path

with tempfile.NamedTemporaryFile("w", delete=False, encoding="utf-8") as f:
    f.write("temporaire")
    nom = f.name

Path(nom).unlink()
```

Pour un dossier temporaire :

```python
import tempfile
from pathlib import Path

with tempfile.TemporaryDirectory() as dossier:
    fichier = Path(dossier) / "test.txt"
    fichier.write_text("ok", encoding="utf-8")
    print(fichier.exists())

print(Path(dossier).exists())
```

**Sortie attendue**

```text
True
False
```

Le dossier est supprimé à la sortie du bloc `with`.

## 9. Ne pas supprimer `.venv` par erreur

`.venv` n'est pas précieux en soi : il se recrée. Mais supprimer le mauvais
dossier peut coûter cher. Avant toute suppression récursive, affichez le chemin
absolu et demandez confirmation si l'opération est lancée par un humain.

```python
from pathlib import Path

cible = Path("a_supprimer").resolve()
print("cible :", cible)
reponse = input("Confirmer la suppression ? (oui/non) ")
if reponse.strip().lower() == "oui":
    import shutil
    shutil.rmtree(cible)
```

## 10. Pièges

1. `rmtree` sur un chemin construit par concaténation fragile.
2. Supprimer un dossier non vide avec `rmdir`.
3. Oublier `missing_ok` et lever une exception inutile.
4. Suivre des liens symboliques sans le savoir.
5. Utiliser un chemin relatif alors que le répertoire courant a changé.
6. Supprimer des données utilisateur sans sauvegarde.

## 11. Mise en pratique

```python
from pathlib import Path

def nettoyer(dossier):
    dossier = Path(dossier)
    if not dossier.is_dir():
        print("dossier absent")
        return
    for fichier in dossier.glob("*.tmp"):
        fichier.unlink()
        print("supprimé :", fichier.name)


nettoyer("cache")
```

Cette fonction ne supprime que les fichiers `.tmp` du dossier ciblé.

## Points clés

- `os.remove` / `Path.unlink` suppriment un fichier.
- `rmdir` supprime seulement un dossier vide.
- `shutil.rmtree` supprime un dossier et tout son contenu.
- `missing_ok=True` ignore l'absence.
- Vérifiez le type et le chemin avant toute suppression.
- `tempfile` gère proprement les fichiers temporaires.

## Exercices

1. Supprimer un fichier s'il existe.
2. Supprimer un dossier vide avec `pathlib`.
3. Supprimer récursivement un dossier après confirmation.
4. Nettoyer les fichiers `.tmp` d'un dossier.
5. Créer puis supprimer un dossier temporaire.
