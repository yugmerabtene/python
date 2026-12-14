# Chapitre 36 — Lire un fichier

## Objectifs

- Ouvrir un fichier en lecture avec le bon encodage.
- Lire tout le contenu, ligne par ligne ou par morceaux.
- Utiliser `with` pour fermer automatiquement.
- Gérer les fichiers absents et les erreurs d'encodage.

---

## 1. Ouvrir avec `with`

On crée d'abord un petit fichier d'exemple, puis on le lit :

```python
# Exemple : Ouvrir avec with.
with open("exemple.txt", "w", encoding="utf-8") as f:
    f.write("ligne 1\nligne 2\nligne 3\n")

with open("exemple.txt", encoding="utf-8") as f:
    contenu = f.read()

print(contenu)
```

**Sortie attendue**

```text
ligne 1
ligne 2
ligne 3
```

`with` ferme le fichier à la fin du bloc, même en cas d'exception. C'est la
manière recommandée.

Le mode par défaut est `"r"` (lecture, texte). Précisez toujours
`encoding="utf-8"` pour éviter les surprises selon la plateforme.

## 2. Préparer un fichier d'exemple

```python
# Exemple : Préparer un fichier d'exemple.
with open("exemple.txt", "w", encoding="utf-8") as f:
    f.write("ligne 1\nligne 2\nligne 3\n")
```

## 3. `read()` : tout le contenu

```python
# Exemple : read() : tout le contenu.
with open("exemple.txt", encoding="utf-8") as f:
    contenu = f.read()

print(contenu)
```

**Sortie attendue**

```text
ligne 1
ligne 2
ligne 3
```

`read()` renvoie une seule chaîne, sauts de ligne compris.

## 4. `readline()` : une ligne

```python
# Exemple : readline() : une ligne.
with open("exemple.txt", encoding="utf-8") as f:
    print(repr(f.readline()))
    print(repr(f.readline()))
```

**Sortie attendue**

```text
'ligne 1\n'
'ligne 2\n'
```

La chaîne contient le `\n` final.

## 5. `readlines()` : toutes les lignes

```python
# Exemple : readlines() : toutes les lignes.
with open("exemple.txt", encoding="utf-8") as f:
    lignes = f.readlines()

print(lignes)
```

**Sortie attendue**

```text
['ligne 1\n', 'ligne 2\n', 'ligne 3\n']
```

## 6. Itérer sur le fichier

Plus économe en mémoire pour les gros fichiers :

```python
# Exemple : Itérer sur le fichier.
with open("exemple.txt", encoding="utf-8") as f:
    for numero, ligne in enumerate(f, start=1):
        print(numero, ligne.strip())
```

**Sortie attendue**

```text
1 ligne 1
2 ligne 2
3 ligne 3
```

`strip()` retire le `\n` et les espaces autour.

## 7. Lire par morceaux

```python
# Exemple : Lire par morceaux.
with open("exemple.txt", encoding="utf-8") as f:
    morceau = f.read(7)

print(repr(morceau))
```

**Sortie attendue**

```text
'ligne 1'
```

Un argument de `read(n)` limite à `n` caractères.

## 8. `seek` et `tell`

```python
# Exemple : seek et tell.
with open("exemple.txt", encoding="utf-8") as f:
    print(f.tell())
    f.read(5)
    print(f.tell())
    f.seek(0)
    print(f.read(5))
```

**Sortie attendue**

```text
0
5
ligne
```

- `tell()` donne la position courante.
- `seek(0)` revient au début.

Ces opérations sont surtout utiles pour les fichiers binaires ou les accès
aléatoires.

## 9. Fichier absent

```python
# Exemple : Fichier absent.
try:
    with open("absent.txt", encoding="utf-8") as f:
        contenu = f.read()
except FileNotFoundError:
    print("fichier introuvable")
```

**Sortie attendue**

```text
fichier introuvable
```

Vérifier d'abord est aussi possible :

```python
# Exemple : Fichier absent.
from pathlib import Path

if Path("absent.txt").exists():
    print("présent")
else:
    print("absent")
```

**Sortie attendue**

```text
absent
```

## 10. Erreur d'encodage

On fabrique un fichier binaire qui n'est pas de l'UTF-8 valide :

```python
# Exemple : Erreur d'encodage.
from pathlib import Path

Path("binaire.dat").write_bytes(b"\xff\xfe\x00")

try:
    with open("binaire.dat", encoding="utf-8") as f:
        f.read()
except UnicodeDecodeError:
    print("encodage incompatible")
```

**Sortie attendue**

```text
encodage incompatible
```

Pour un vrai fichier binaire, ouvrez en mode `"rb"` et lisez des octets.

## 11. `pathlib` : alternative moderne

```python
# Exemple : pathlib : alternative moderne.
from pathlib import Path

p = Path("exemple.txt")
print(p.exists())
print(p.read_text(encoding="utf-8"))
```

**Sortie attendue**

```text
True
ligne 1
ligne 2
ligne 3
```

`read_text` lit tout le contenu. Pour de gros fichiers, l'itération avec `open`
reste préférable.

## 12. Compteur de lignes et de mots

```python
# Exemple : Compteur de lignes et de mots.
with open("exemple.txt", encoding="utf-8") as f:
    lignes = 0
    mots = 0
    for ligne in f:
        lignes += 1
        mots += len(ligne.split())

print(lignes, mots)
```

**Sortie attendue**

```text
3 6
```

## 13. Pièges

1. Oublier `encoding="utf-8"` et obtenir des caractères incorrects.
2. Ne pas fermer le fichier sans `with`.
3. Lire un énorme fichier avec `read()` et saturer la mémoire.
4. Oublier que chaque ligne contient `\n`.
5. Confondre `readlines()` (liste) et l'itération (flux).
6. Ouvrir un fichier binaire en mode texte.

## 14. Mise en pratique

Lire une liste de produits depuis un fichier texte :

```python
# Écrit trois produits, un par ligne.
with open("produits.txt", "w", encoding="utf-8") as f:
    f.write("Café\nSnack\nEau\n")

# Relit le fichier et ignore les lignes vides.
with open("produits.txt", encoding="utf-8") as f:
    produits = [ligne.strip() for ligne in f if ligne.strip()]

print(produits)
```

Avec un fichier contenant `Café`, `Snack`, `Eau` :

**Sortie attendue**

```text
['Café', 'Snack', 'Eau']
```

## Projet — le distributeur

Au démarrage, le programme lit le catalogue du projet.

```python
import json
from pathlib import Path

# Depuis la racine du cours, le catalogue est dans
# projets/poo/iteration-02/produits.json.
with Path("projets/poo/iteration-02/produits.json").open(encoding="utf-8") as fichier:
    produits = json.load(fichier)

# Le catalogue contient une liste de produits.
print(len(produits))
```

**Sortie attendue**

```text
4
```

Si vous lancez le script depuis le dossier `projets/poo/iteration-02`, utilisez
simplement `produits.json`.

## Points clés

- `with open(...)` ferme le fichier automatiquement.
- `read` lit tout, `readline` une ligne, l'itération lit ligne par ligne.
- `seek` et `tell` gèrent la position.
- `FileNotFoundError` et `UnicodeDecodeError` se traitent explicitement.
- `pathlib` simplifie les chemins et la lecture.
- Précisez l'encodage `utf-8`.

## Exercices

1. Lire un fichier et afficher son nombre de lignes.
2. Afficher chaque ligne précédée de son numéro.
3. Compter les mots d'un fichier.
4. Gérer proprement un fichier absent.
5. Lire un fichier avec `pathlib`.
