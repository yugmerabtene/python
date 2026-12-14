# Chapitre 05 — Types de données

## Objectifs

- Connaître les types natifs et leur rôle.
- Distinguer types mutables et immuables.
- Comprendre `type()`, `isinstance()` et la hiérarchie des types.
- Savoir quand un type est hashable.

---

## 1. Pourquoi les types comptent

Le type détermine :

- les opérations autorisées ;
- la mutabilité de l'objet ;
- l'occupation mémoire ;
- le comportement dans les comparaisons et les collections.

```python
x = 10
y = "10"
print(x + 1)     # 11
print(y + "1")   # 101
```

**Sortie attendue**

```text
11
101
```

Même apparence, comportements différents.

## 2. Les grands groupes

| Groupe | Types | Exemple |
|--------|-------|---------|
| Texte | `str` | `"bonjour"` |
| Entiers | `int` | `42` |
| Flottants | `float` | `3.14` |
| Complexes | `complex` | `2+3j` |
| Séquences | `list`, `tuple`, `range` | `[1, 2]`, `(1, 2)`, `range(3)` |
| Tableaux de valeurs | `bytes`, `bytearray`, `memoryview` | `b"abc"` |
| Ensembles | `set`, `frozenset` | `{1, 2}` |
| Associations | `dict` | `{"a": 1}` |
| Booléens | `bool` | `True` |
| Absence de valeur | `NoneType` | `None` |

## 3. `type()` et `isinstance()`

```python
# Exemple : type() et isinstance().
print(type(42))
print(type(3.14))
print(type("abc"))
print(type([1, 2]))
print(type((1, 2)))
print(type({1, 2}))
print(type({"a": 1}))
print(type(None))
```

**Sortie attendue**

```text
<class 'int'>
<class 'float'>
<class 'str'>
<class 'list'>
<class 'tuple'>
<class 'set'>
<class 'dict'>
<class 'NoneType'>
```

`isinstance()` est préférable pour tester un type, car il respecte l'héritage :

```python
print(isinstance(42, int))          # True
print(isinstance(True, int))        # True
print(isinstance(42, (int, float))) # True
print(isinstance(42, str))          # False
```

`type(x) is int` est plus strict et ignore les sous-classes.

## 4. `bool` est une sous-classe de `int`

```python
print(isinstance(True, int))  # True
print(True + True)            # 2
print(int(False))             # 0
```

**Sortie attendue**

```text
True
2
0
```

`True` vaut `1`, `False` vaut `0`. C'est pratique mais peut surprendre :
`sum([True, False, True])` renvoie `2`.

## 5. Mutabilité

Un objet mutable peut être modifié sur place ; un objet immuable ne peut pas.

| Immuables | Mutables |
|-----------|----------|
| `int`, `float`, `complex` | `list` |
| `str` | `dict` |
| `tuple` | `set` |
| `frozenset` | `bytearray` |
| `bool`, `None` | objets personnalisés (par défaut) |

```python
liste = [1, 2]
liste.append(3)
print(liste)          # [1, 2, 3]

texte = "ab"
nouveau = texte + "c"
print(texte)          # ab
print(nouveau)        # abc
```

La concaténation d'une chaîne ne modifie pas `texte` : elle crée une nouvelle
chaîne.

## 6. Hashability

Un objet est **hashable** s'il possède une hash value stable et une méthode
`__eq__` cohérente : deux objets égaux doivent avoir le même hash. Seuls les
objets hashables peuvent servir de clé de dictionnaire ou d'élément d'ensemble.

- Les immuables sont généralement hashables.
- Les mutables (`list`, `dict`, `set`) ne le sont pas.
- Un `tuple` n'est hashable que si tous ses éléments le sont.

```python
d = {}
d[(1, 2)] = "ok"
print(d)   # {(1, 2): 'ok'}

d[[1, 2]] = "erreur"
```

```text
TypeError: unhashable type: 'list'
```

## 7. Séquences

Une séquence est un ordre d'éléments accessible par indice.

```python
# Exemple : Séquences.
s = "abc"
l = [1, 2, 3]
t = (1, 2, 3)
r = range(3)

print(s[0], l[1], t[2])
print(list(r))
```

**Sortie attendue**

```text
a 2 3
[0, 1, 2]
```

Toutes les séquences supportent `len()`, l'indexation, le slicing et
l'itération. Leur mutabilité varie.

## 8. Types binaires

- `bytes` : suite d'octets immuable, préfixée `b`.
- `bytearray` : version mutable de `bytes`.
- `memoryview` : vue mémoire sans copie.

```python
# Exemple : Types binaires.
data = b"abc"
print(data)
print(list(data))
print(data.decode())
```

**Sortie attendue**

```text
b'abc'
[97, 98, 99]
abc
```

Ces types sont utiles pour les fichiers binaires, le réseau et l'encodage.

## 9. Conversion explicite

```python
# Exemple : Conversion explicite.
print(int("42"))
print(float("3.5"))
print(str(3.0))
print(list("abc"))
print(tuple([1, 2]))
print(set([1, 1, 2]))
print(dict([("a", 1), ("b", 2)]))
```

**Sortie attendue**

```text
42
3.5
3.0
['a', 'b', 'c']
(1, 2)
{1, 2}
{'a': 1, 'b': 2}
```

Une conversion impossible lève une exception :

```python
# Exemple : Conversion explicite.
int("abc")
```

```text
ValueError: invalid literal for int() with base 10: 'abc'
```

## 10. Le type est-il fixe ?

Pour un objet donné, oui. Pour un nom, non :

```python
x = 1
print(type(x))   # <class 'int'>
x = "un"
print(type(x))   # <class 'str'>
```

L'objet `1` reste un `int` ; le nom `x` pointe vers un autre objet.

## Projet — le distributeur

Un produit combine plusieurs types.

```python
# Un produit du catalogue : un dictionnaire avec plusieurs types.
produit = {"id": 1, "nom": "Café", "prix": 150, "stock": 5}

print(type(produit["nom"]).__name__)        # str
print(type(produit["prix"]).__name__)       # int
print(type(produit["stock"] > 0).__name__)  # bool
```

**Sortie attendue**

```text
str
int
bool
```

Le nom est une chaîne, le prix et le stock des entiers, la disponibilité un
booléen.

## Points clés

- `type()` donne le type exact ; `isinstance()` respecte l'héritage.
- `bool` est une sous-classe de `int`.
- Mutable : `list`, `dict`, `set`, `bytearray`.
- Immuable : `int`, `float`, `str`, `tuple`, `frozenset`, `None`.
- Seuls les objets hashables peuvent être clés ou éléments d'ensemble.
- Les conversions sont explicites et peuvent lever `ValueError`.

## Exercices

1. Afficher le type de dix valeurs différentes.
2. Tester si un `tuple` contenant une liste est hashable.
3. Convertir une chaîne en liste, en tuple et en ensemble.
4. Expliquer pourquoi `True + True` vaut `2`.
