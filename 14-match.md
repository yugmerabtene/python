# Chapitre 14 — `match` / `case`

## Objectifs

- Comprendre le filtrage par motifs (structural pattern matching).
- Utiliser motifs littéraux, alternatives, gardes et jokers.
- Filtrer séquences, dictionnaires et objets.
- Connaître les limites et les pièges.

---

## 1. Principe

`match` (Python 3.10+) compare une valeur à une série de **motifs**. Ce n'est pas
un simple `switch` : les motifs peuvent déstructurer des données.

```python
# Exemple : Principe.
def classer(code):
    match code:
        case 200:
            return "succès"
        case 404:
            return "introuvable"
        case _:
            return "autre"


print(classer(200))
print(classer(404))
print(classer(500))
```

**Sortie attendue**

```text
succès
introuvable
autre
```

`_` est le **joker** : il correspond à tout et ne capture rien.

## 2. Alternatives

```python
# Exemple : Alternatives.
def categorie(code):
    match code:
        case 200 | 201 | 204:
            return "succès"
        case 400 | 422:
            return "erreur client"
        case _:
            return "autre"


print(categorie(204))
print(categorie(422))
```

**Sortie attendue**

```text
succès
erreur client
```

## 3. Capture de valeur

Un nom non qualifié capture la valeur :

```python
# Exemple : Capture de valeur.
def decrire(x):
    match x:
        case 0:
            return "zéro"
        case n:
            return f"valeur {n}"


print(decrire(7))
```

**Sortie attendue**

```text
valeur 7
```

Attention : un nom de capture correspond à **tout**. Un `case` de capture placé
avant d'autres cas les rend inaccessibles et provoque une `SyntaxError` à la
compilation (`name capture 'n' makes remaining patterns unreachable`).

## 4. Gardes (`if`)

Un motif peut être précisé par une garde :

```python
# Exemple : Gardes (if).
def signe(x):
    match x:
        case n if n > 0:
            return "positif"
        case n if n < 0:
            return "négatif"
        case _:
            return "nul"


print(signe(-3))
```

**Sortie attendue**

```text
négatif
```

## 5. Motifs de séquence

```python
# Exemple : Motifs de séquence.
def paire(valeurs):
    match valeurs:
        case []:
            return "vide"
        case [x]:
            return f"un élément : {x}"
        case [x, y]:
            return f"deux éléments : {x}, {y}"
        case [premier, *reste]:
            return f"premier {premier}, reste {reste}"


print(paire([]))
print(paire([1]))
print(paire([1, 2]))
print(paire([1, 2, 3]))
```

**Sortie attendue**

```text
vide
un élément : 1
deux éléments : 1, 2
premier 1, reste [2, 3]
```

Les tuples et les listes sont filtrés de la même façon. `*reste` capture le
reste sous forme de liste.

## 6. Motifs de dictionnaire

```python
# Exemple : Motifs de dictionnaire.
def decrire_utilisateur(data):
    match data:
        case {"nom": nom, "age": age}:
            return f"{nom} a {age} ans"
        case {"nom": nom}:
            return f"{nom}, âge inconnu"
        case _:
            return "invalide"


print(decrire_utilisateur({"nom": "Alice", "age": 30}))
print(decrire_utilisateur({"nom": "Bob", "ville": "Lyon"}))
```

**Sortie attendue**

```text
Alice a 30 ans
Bob, âge inconnu
```

Un motif de dictionnaire ne vérifie que les clés mentionnées. Les autres clés
sont ignorées, sauf si vous demandez le reste avec `**reste`.

```python
# Exemple : Motifs de dictionnaire.
data = {"nom": "Alice", "age": 30, "ville": "Lyon"}

match data:
    case {"nom": nom, **reste}:
        print(nom, reste)
```

**Sortie attendue**

```text
Alice {'age': 30, 'ville': 'Lyon'}
```

## 7. Motifs de classe

```python
# Exemple : Motifs de classe.
class Point:
    __match_args__ = ("x", "y")

    def __init__(self, x, y):
        self.x = x
        self.y = y


def position(p):
    match p:
        case Point(0, 0):
            return "origine"
        case Point(x, 0):
            return f"sur l'axe x en {x}"
        case Point(x=x, y=y):
            return f"point ({x}, {y})"


print(position(Point(0, 0)))
print(position(Point(3, 0)))
print(position(Point(3, 4)))
```

**Sortie attendue**

```text
origine
sur l'axe x en 3
point (3, 4)
```

Les motifs de classe utilisent `__match_args__` pour l'ordre positionnel, ou des
noms d'attributs.

## 8. Motifs de valeur

Pour comparer à une constante (au lieu de capturer), utilisez un nom qualifié
(pointé) :

```python
# Exemple : Motifs de valeur.
from enum import Enum


class Couleur(Enum):
    ROUGE = 1
    VERT = 2


def nom(c):
    match c:
        case Couleur.ROUGE:
            return "rouge"
        case Couleur.VERT:
            return "vert"


print(nom(Couleur.VERT))
```

**Sortie attendue**

```text
vert
```

`case Couleur.ROUGE` compare à la valeur. `case ROUGE` aurait créé une capture.

## 9. Pas de « fallthrough »

Contrairement au `switch` de C, il n'y a pas de passage automatique au cas
suivant. Un seul cas s'exécute.

```python
# Exemple : Pas de « fallthrough ».
def test(x):
    match x:
        case 1:
            print("un")
        case 2:
            print("deux")


test(1)
```

**Sortie attendue**

```text
un
```

## 10. `match` n'est pas obligatoire

Pour un simple test de valeur, `if` / `elif` reste plus lisible. `match` brille
quand il faut déstructurer des données.

Comparaison :

```python
code = 200

# if / elif
if code == 200 or code == 201:
    ...

# match
match code:
    case 200 | 201:
        ...
```

## 11. Pièges

1. Un `case nom:` capture tout ; placé avant d'autres cas, il rend les suivants
   inaccessibles et provoque une `SyntaxError` à la compilation.
2. `case _` doit être placé en dernier.
3. Les alternatives `a | b` doivent lier exactement les mêmes noms dans chaque
   branche.
4. Les motifs de dictionnaire ne sont pas exhaustifs par défaut.
5. L'ordre des cas compte : le premier motif qui correspond gagne.
6. Les variables capturées restent accessibles après le `match` (portée locale).

## Points clés

- `match` filtre par motifs structurels.
- `_` est le joker ; un nom capture.
- `|` combine des alternatives ; `if` ajoute une garde.
- Les séquences, dictionnaires et objets peuvent être déstructurés.
- Il n'y a pas de fallthrough.
- Pour un simple switch de valeurs, `if` / `elif` suffit souvent.

## Exercices

1. Associer un code HTTP à un message avec `match`.
2. Filtrer une liste selon sa longueur (vide, un, deux, plusieurs).
3. Extraire `nom` et `age` d'un dictionnaire avec un motif.
4. Ajouter une garde pour classer des nombres.
5. Écrire un `match` avec `case n:` avant `case 0:`, observer la `SyntaxError`,
   puis corriger l'ordre.
