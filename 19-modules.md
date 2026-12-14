# Chapitre 19 — Modules et packages

## Objectifs

- Importer un module et utiliser son espace de noms.
- Créer ses propres modules et packages.
- Comprendre `if __name__ == "__main__"`.
- Gérer les imports et éviter les cycles.

---

## 1. Importer un module

Un module est un fichier `.py`. La bibliothèque standard en fournit des
centaines.

```python
# Exemple : Importer un module.
import math

print(math.sqrt(16))
print(math.pi)
```

**Sortie attendue**

```text
4.0
3.141592653589793
```

L'import charge le module une seule fois, puis le met en cache dans
`sys.modules`.

## 2. Formes d'import

```python
# Exemple : Formes d'import.
import math
from math import sqrt, pi
from math import sqrt as racine
import math as m
```

```python
# Exemple : Formes d'import.
print(sqrt(9))
print(racine(25))
print(m.floor(3.7))
```

**Sortie attendue**

```text
3.0
5.0
3
```

Évitez `from module import *` : cela pollue l'espace de noms et masque l'origine
des fonctions.

## 3. Créer un module

Créer `calculs.py` :

```python
# Exemple : Créer un module.
def addition(a, b):
    return a + b


def multiplication(a, b):
    return a * b


PI = 3.14159
```

Créer `main.py` au même niveau :

```python
# Exemple : Créer un module.
import calculs

print(calculs.addition(2, 3))
print(calculs.PI)
```

**Sortie attendue**

```text
5
3.14159
```

Le nom du module est le nom du fichier sans `.py`.

## 4. Le bloc `if __name__ == "__main__"`

Quand un fichier est exécuté directement, `__name__` vaut `"__main__"`. Quand il
est importé, `__name__` vaut le nom du module.

`calculs.py` :

```python
# Exemple : Le bloc if __name__ == "__main__".
def addition(a, b):
    return a + b


if __name__ == "__main__":
    print(addition(1, 2))
```

- `python calculs.py` affiche `3`.
- `import calculs` n'affiche rien.

C'est le moyen standard de séparer le code réutilisable du code de
démonstration.

## 5. Packages

Un package est un dossier contenant des modules et un fichier `__init__.py`.

```text
monsac/
├── __init__.py
├── monnaie.py
└── produits.py
```

`monnaie.py` :

```python
# Exemple : Packages.
PIECES = (10, 20, 50, 100, 200)
```

`produits.py` :

```python
# Exemple : Packages.
PRODUITS = [{"nom": "Café", "prix": 150}]
```

`__init__.py` peut être vide ou exposer une API :

```python
# Exemple : Packages.
from .monnaie import PIECES
from .produits import PRODUITS

__all__ = ["PIECES", "PRODUITS"]
```

Utilisation :

```python
# Exemple : Packages.
from monsac import PIECES, PRODUITS

print(PIECES)
print(PRODUITS[0]["nom"])
```

**Sortie attendue**

```text
(10, 20, 50, 100, 200)
Café
```

Depuis Python 3.3, `__init__.py` n'est plus obligatoire pour les packages
« namespace », mais il reste recommandé pour les projets classiques.

## 6. Imports relatifs

Dans un package :

```python
# Exemple : Imports relatifs.
from .monnaie import PIECES
from ..utilitaires import log
```

- `.` désigne le package courant.
- `..` désigne le package parent.

Les imports relatifs ne fonctionnent que dans un package, pas dans un script
exécuté directement.

## 7. `sys.path` et résolution

Python cherche les modules dans :

1. le dossier du script ;
2. les chemins de `PYTHONPATH` ;
3. les dossiers d'installation de Python.

```python
# Exemple : sys.path et résolution.
import sys

for chemin in sys.path:
    print(chemin)
```

Si un module est introuvable, vérifiez que le dossier est dans `sys.path` et que
le nom du fichier est correct.

`ModuleNotFoundError` signifie souvent que l'on a lancé le script depuis le
mauvais dossier.

## 8. Recharger un module

En développement interactif, un module déjà importé n'est pas relu :

```python
# Exemple : Recharger un module.
import importlib
import calculs

importlib.reload(calculs)
```

À éviter dans du code de production.

## 9. Inspecter un module

```python
# Exemple : Inspecter un module.
import math

print(math.__name__)
print(dir(math)[:5])
```

`dir()` liste les noms exposés. `__doc__` contient la docstring du module.

## 10. Imports circulaires

Un cycle d'imports se produit quand deux modules s'importent mutuellement :

```text
a.py  -> importe b
b.py  -> importe a
```

Symptômes : `ImportError`, attributs manquants, comportements dépendants de
l'ordre d'import.

Solutions :

- déplacer le code partagé dans un troisième module ;
- importer à l'intérieur d'une fonction ;
- utiliser des imports locaux ;
- revoir l'architecture.

## 11. Bonnes pratiques

- Un module = une responsabilité claire.
- Imports en haut du fichier, sauf raison particulière.
- Ordre : bibliothèque standard, dependencies externes, modules locaux.
- Noms de modules en `snake_case`.
- Éviter `import *`.
- Protéger le code de démonstration avec `if __name__ == "__main__"`.

## 12. Mise en pratique

1. Créer `monnaie.py` avec une fonction `centimes_en_euros`.
2. Créer `main.py` qui l'importe et l'appelle.
3. Ajouter `if __name__ == "__main__"` dans les deux fichiers.
4. Exécuter chaque fichier et observer la différence.

## Projet — le distributeur

Le fichier `distributeur.py` peut être exécuté ou importé. Le garde suivant évite
de lancer le menu lors d'un import :

```python
# Ce bloc n'est exécuté que si le fichier est lancé directement.
if __name__ == "__main__":
    main()
```

Le fichier peut être exécuté directement. Pour réutiliser ses fonctions dans un
autre script, il faut ajouter son dossier à `sys.path`, puis importer le module.
Les dossiers `iteration-01` et `iteration-02` contiennent un tiret : ils ne
peuvent pas être utilisés directement dans un `import` classique, mais le dossier
qui contient `distributeur.py` peut être ajouté au chemin de recherche.

```python
import sys
from pathlib import Path

# Ajoute le dossier de l'itération au chemin de recherche des modules.
sys.path.insert(0, str(Path("projets/poo/iteration-02")))

# Importe la fonction depuis le fichier distributeur.py.
from distributeur import calculer_rendu

# 30 centimes à rendre avec une pièce de 20 et une de 10.
print(calculer_rendu(30, {20: 1, 10: 1}))
```

**Sortie attendue**

```text
{20: 1, 10: 1}
```

Un module bien isolé rend le code réutilisable et testable.

## Points clés

- Un module est un fichier `.py` ; un package est un dossier de modules.
- `import` charge et met en cache.
- `if __name__ == "__main__"` distingue exécution et import.
- `__init__.py` structure un package classique.
- Évitez les imports circulaires et `import *`.
- `sys.path` détermine où Python cherche les modules.

## Exercices

1. Créer un module `geometrie.py` avec `aire_rectangle`.
2. Créer un package `boutique` avec `monnaie.py` et `produits.py`.
3. Provoquer un import circulaire, puis le corriger.
4. Afficher les cinq premiers noms de `dir(math)`.
