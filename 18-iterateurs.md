# Chapitre 18 — Iterators et generators

## Objectifs

- Distinguer iterable et iterator.
- Utiliser `iter()` et `next()`.
- Créer un iterator personnalisé.
- Explorer `itertools` et les generator expressions.

---

## 1. Iterable et iterator

- Un **iterable** est un objet qui peut fournir un iterator (`__iter__`).
- Un **iterator** est un objet qui produit des valeurs une par une
  (`__next__`) et garde un état interne.

Exemples d'iterables : liste, tuple, chaîne, dictionnaire, ensemble, fichier,
`range`.

```python
# Exemple : Iterable et iterator.
liste = [1, 2, 3]
it = iter(liste)
print(it)
print(next(it))
print(next(it))
print(next(it))
```

**Sortie attendue** (adresse variable)

```text
<list_iterator object at 0x...>
1
2
3
```

Après la dernière valeur :

```python
# Exemple : Iterable et iterator.
next(it)
```

```text
StopIteration
```

## 2. `for` utilise un iterator

```python
# Exemple : for utilise un iterator.
for x in [1, 2, 3]:
    print(x)
```

Le `for` appelle `iter()` puis `next()` jusqu'à `StopIteration`. C'est pourquoi
on peut parcourir un fichier ligne par ligne sans tout charger en mémoire.

## 3. Iterator personnalisé

```python
# Exemple : Iterator personnalisé.
class Compteur:
    def __init__(self, maximum):
        self.maximum = maximum
        self.courant = 0

    def __iter__(self):
        return self

    def __next__(self):
        if self.courant >= self.maximum:
            raise StopIteration
        self.courant += 1
        return self.courant


for n in Compteur(3):
    print(n)
```

**Sortie attendue**

```text
1
2
3
```

Un iterator est **à usage unique** : une fois épuisé, il le reste.

```python
# Exemple : Iterator personnalisé.
c = Compteur(2)
print(list(c))
print(list(c))
```

**Sortie attendue**

```text
[1, 2]
[]
```

## 4. Iterable et iterator

```python
# Exemple : iterable et iterator.
liste = [1, 2, 3]
print(iter(liste) is liste)

it = iter(liste)
print(iter(it) is it)
```

**Sortie attendue**

```text
False
True
```

Un iterator est son propre iterator : `__iter__` renvoie `self`.

## 5. `StopIteration`

Ne l'utilisez pas comme signal métier. C'est la convention du protocole
d'itération.

```python
# Exemple : StopIteration.
it = iter([])
try:
    print(next(it))
except StopIteration:
    print("plus rien")
```

**Sortie attendue**

```text
plus rien
```

## 6. Generators

Un generator est une fonction contenant `yield`. Il produit un iterator.

```python
# Exemple : Generators.
def pairs(maximum):
    for n in range(maximum):
        if n % 2 == 0:
            yield n


print(list(pairs(10)))
```

**Sortie attendue**

```text
[0, 2, 4, 6, 8]
```

Le generator suspend son exécution à chaque `yield` et la reprend au `next()`
suivant.

```python
# Exemple : Generators.
def demonstration():
    print("début")
    yield 1
    print("milieu")
    yield 2
    print("fin")


for v in demonstration():
    print("reçu", v)
```

**Sortie attendue**

```text
début
reçu 1
milieu
reçu 2
fin
```

## 7. Generator expression

Comme une list comprehension, mais entre parenthèses, et en lazy evaluation :

```python
# Exemple : Generator expression.
carres = (n * n for n in range(5))
print(carres)
print(list(carres))
```

**Sortie attendue** (adresse variable)

```text
<generator object <genexpr> at 0x...>
[0, 1, 4, 9, 16]
```

Une generator expression ne crée pas de liste en mémoire. Très utile pour
`sum`, `max`, `any`, `all`.

```python
# Exemple : Generator expression.
print(sum(n * n for n in range(1, 4)))
```

**Sortie attendue**

```text
14
```

## 8. `yield from`

Délègue à un autre iterable :

```python
# Exemple : yield from.
def chaine():
    yield from [1, 2]
    yield from [3, 4]


print(list(chaine()))
```

**Sortie attendue**

```text
[1, 2, 3, 4]
```

## 9. `itertools` : sélection utile

Toujours importer explicitement :

```python
# Exemple : itertools : sélection utile.
import itertools
```

### `count`, `cycle`, `repeat`

```python
# Exemple : count, cycle, repeat.
import itertools

print(list(itertools.islice(itertools.count(10, 2), 3)))
print(list(itertools.islice(itertools.cycle("ab"), 5)))
print(list(itertools.repeat("x", 3)))
```

**Sortie attendue**

```text
[10, 12, 14]
['a', 'b', 'a', 'b', 'a']
['x', 'x', 'x']
```

`count` et `cycle` sont infinis : limitez-les avec `islice`.

### `chain`, `zip_longest`

```python
# Exemple : chain, zip_longest.
import itertools

print(list(itertools.chain([1, 2], [3, 4])))
print(list(itertools.zip_longest([1, 2], ["a"], fillvalue="-")))
```

**Sortie attendue**

```text
[1, 2, 3, 4]
[(1, 'a'), (2, '-')]
```

### `product`, `combinations`, `permutations`

```python
# Exemple : product, combinations, permutations.
import itertools

print(list(itertools.product([0, 1], repeat=2)))
print(list(itertools.combinations("abc", 2)))
print(list(itertools.permutations("ab")))
```

**Sortie attendue**

```text
[(0, 0), (0, 1), (1, 0), (1, 1)]
[('a', 'b'), ('a', 'c'), ('b', 'c')]
[('a', 'b'), ('b', 'a')]
```

### `groupby`

```python
# Exemple : groupby.
import itertools

donnees = [("a", 1), ("a", 2), ("b", 3)]
for cle, groupe in itertools.groupby(donnees, key=lambda x: x[0]):
    print(cle, list(groupe))
```

**Sortie attendue**

```text
a [('a', 1), ('a', 2)]
b [('b', 3)]
```

`groupby` regroupe des éléments **consécutifs** : triez d'abord si nécessaire.

## 10. Quand utiliser un generator ?

- Traiter de gros fichiers ligne par ligne.
- Produire une séquence potentiellement infinie.
- Économiser la mémoire.
- Chaîner des traitements.

Attention : un generator ne peut être parcouru qu'une fois. Si vous devez
itérer plusieurs fois, matérialisez une liste.

## 11. Pièges

1. Appeler `next()` sur un iterator épuisé lève `StopIteration`.
2. `list(generator)` consomme le generator.
3. `itertools.count()` est infini : utilisez `islice`.
4. `groupby` exige des clés consécutives.
5. Ne levez pas `StopIteration` manuellement dans une generator function pour
   signaler une erreur métier (depuis Python 3.7, cela devient
   `RuntimeError`).

## Points clés

- Un iterable fournit un iterator ; un iterator produit des valeurs.
- `iter()` et `next()` implémentent le protocole.
- `yield` crée un lazy generator et à usage unique.
- Les generator expressions évitent les listes intermédiaires.
- `itertools` fournit des iterators puissants.
- Limitez toujours les iterators infinis.

## Exercices

1. Créer un iterator qui renvoie les carrés jusqu'à un maximum.
2. Écrire un generator de lignes non vides d'une liste.
3. Utiliser `itertools.chain` pour concaténer trois iterables.
4. Générer les combinaisons de deux lettres parmi quatre.
5. Montrer qu'un generator épuisé ne produit plus rien.
