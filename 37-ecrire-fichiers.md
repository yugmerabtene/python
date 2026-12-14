# Chapitre 37 — Écrire et créer des fichiers

## Objectifs

- Choisir entre écrasement, ajout et création exclusive.
- Écrire du texte et des lignes.
- Garantir un encodage cohérent.
- Éviter les pertes de données.

---

## 1. Modes d'ouverture

| Mode | Effet |
|------|-------|
| `"r"` | lecture (défaut) |
| `"w"` | écriture, écrase le fichier |
| `"a"` | ajout en fin de fichier |
| `"x"` | création, échoue si le fichier existe |
| `"b"` | mode binaire |
| `"+"` | lecture et écriture |

Ajoutez `"b"` pour le binaire (`"rb"`, `"wb"`).

## 2. Écrire avec `"w"`

```python
# Exemple : Écrire avec "w".
with open("notes.txt", "w", encoding="utf-8") as f:
    f.write("première ligne\n")
    f.write("deuxième ligne\n")
```

Le fichier est créé s'il n'existe pas, **écrasé** s'il existe.

```python
# Exemple : Écrire avec "w".
with open("notes.txt", "w", encoding="utf-8") as f:
    f.write("nouveau contenu\n")
```

Après cette seconde écriture, l'ancien contenu a disparu.

## 3. Ajouter avec `"a"`

```python
# Exemple : Ajouter avec "a".
with open("notes.txt", "a", encoding="utf-8") as f:
    f.write("ligne ajoutée\n")
```

`"a"` écrit à la fin sans effacer. Le fichier est créé s'il n'existe pas.

## 4. Créer avec `"x"`

```python
# Exemple : Créer avec "x".
try:
    with open("unique.txt", "x", encoding="utf-8") as f:
        f.write("créé une seule fois\n")
except FileExistsError:
    print("le fichier existe déjà")
```

`"x"` protège contre l'écrasement accidentel.

## 5. `writelines`

```python
# Exemple : writelines.
lignes = ["Café\n", "Snack\n", "Eau\n"]
with open("produits.txt", "w", encoding="utf-8") as f:
    f.writelines(lignes)
```

`writelines` n'ajoute pas de saut de ligne : il faut les inclure.

## 6. `print` vers un fichier

```python
# Exemple : print vers un fichier.
with open("sortie.txt", "w", encoding="utf-8") as f:
    print("bonjour", file=f)
    print("monde", file=f)
```

`print` ajoute un `\n` après chaque appel.

## 7. Vérifier le résultat

```python
# Exemple : Vérifier le résultat.
with open("sortie.txt", encoding="utf-8") as f:
    print(f.read())
```

**Sortie attendue**

```text
bonjour
monde
```

## 8. `pathlib` : `write_text`

```python
# Exemple : pathlib : write_text.
from pathlib import Path

Path("message.txt").write_text("contenu\n", encoding="utf-8")
```

`write_text` écrase le fichier. Pour ajouter, ouvrez en mode `"a"`.

```python
# Exemple : pathlib : write_text.
with open("message.txt", "a", encoding="utf-8") as f:
    f.write("suite\n")
```

## 9. Nouvelle ligne portable

Sous Windows, le saut de ligne natif est `\r\n`. En mode texte, Python traduit
`\n` vers le séparateur de la plateforme.

Pour contrôler précisément :

```python
# Exemple : Nouvelle ligne portable.
with open("fichier.txt", "w", encoding="utf-8", newline="\n") as f:
    f.write("a\nb\n")
```

Pour un échange de données, `newline="\n"` garantit un contenu identique partout.

## 10. Fichiers binaires

```python
# Exemple : Fichiers binaires.
donnees = b"\x00\x01\x02"
with open("donnees.bin", "wb") as f:
    f.write(donnees)
```

On n'utilise pas `encoding` en mode binaire.

## 11. Écriture atomique

Écrire directement dans le fichier final peut le laisser à moitié écrit si le
programme s'arrête. Écrivez dans un fichier temporaire puis renommez :

```python
# Exemple : Écriture atomique.
from pathlib import Path
import os

def ecrire_atomique(chemin, contenu):
    tmp = Path(str(chemin) + ".tmp")
    tmp.write_text(contenu, encoding="utf-8")
    os.replace(tmp, chemin)
```

`os.replace` remplace le fichier de façon atomique sur le même système de
fichiers.

## 12. Pièges

1. Utiliser `"w"` en croyant ajouter : le contenu est écrasé.
2. Oublier `\n` dans `writelines`.
3. Ouvrir en mode binaire et passer une chaîne.
4. Mélanger les encodages entre écriture et lecture.
5. Ne pas fermer le fichier sans `with`.
6. Écrire dans un chemin dont le dossier n'existe pas :

```python
# Exemple : Pièges.
with open("dossier/absent/f.txt", "w") as f:
    f.write("x")
```

```text
FileNotFoundError: [Errno 2] No such file or directory
```

Créez le dossier d'abord :

```python
# Exemple : Pièges.
from pathlib import Path

Path("dossier/absent").mkdir(parents=True, exist_ok=True)
```

## 13. Mise en pratique

Écrire une liste de produits dans un fichier :

```python
produits = ["Café", "Snack", "Eau"]

# Ouvre le fichier en écriture : le contenu précédent est remplacé.
with open("produits.txt", "w", encoding="utf-8") as f:
    for produit in produits:
        f.write(produit + "\n")  # un produit par ligne
```

Vérification :

```python
# Relit tout le fichier d'un coup.
with open("produits.txt", encoding="utf-8") as f:
    print(f.read())
```

**Sortie attendue**

```text
Café
Snack
Eau
```

## Points clés

- `"w"` écrase, `"a"` ajoute, `"x"` crée sans écraser.
- `writelines` n'ajoute pas de `\n`.
- `print(..., file=f)` est pratique.
- `newline="\n"` rend le contenu portable.
- Le mode binaire n'utilise pas d'encodage.
- Écrivez de façon atomique pour les données critiques.

## Exercices

1. Créer un fichier et y écrire trois lignes.
2. Ajouter une ligne sans effacer le contenu.
3. Créer un fichier avec `"x"` et gérer `FileExistsError`.
4. Écrire une liste avec `writelines` en ajoutant les `\n`.
5. Écrire puis relire un fichier en UTF-8.
