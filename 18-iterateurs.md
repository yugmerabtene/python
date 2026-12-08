# Chapitre 18 — Itérateurs et générateurs

## Objectifs

- Distinguer itérable et itérateur.
- Utiliser `iter()` et `next()`.
- Créer un itérateur personnalisé.
- Explorer `itertools` et les expressions génératrices.

---

## 1. Itérable et itérateur

- Un **itérable** est un objet qui peut fournir un itérateur (`__iter__`).
- Un **itérateur** est un objet qui produit des valeurs une par une
  (`__next__`) et garde un état interne.

Exemples d'itérables : liste, tuple, chaîne, dictionnaire, ensemble, fichier,
`range`.

```python
# Exemple : Itérable et itérateur.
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
# Exemple : Itérable et itérateur.
next(it)
```

```text
StopIteration
```

## 2. `for` utilise un itérateur

```python
# Exemple : for utilise un itérateur.
for x in [1, 2, 3]:
    print(x)
```

Le `for` appelle `iter()` puis `next()` jusqu'à `StopIteration`. C'est pourquoi
on peut parcourir un fichier ligne par ligne sans tout charger en mémoire.

## 3. Itérateur personnalisé

```python
# Exemple : Itérateur personnalisé.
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

Un itérateur est **à usage unique** : une fois épuisé, il le reste.

```python
# Exemple : Itérateur personnalisé.
c = Compteur(2)
print(list(c))
print(list(c))
```

**Sortie attendue**

```text
[1, 2]
[]
```

## 4. Itérable vs itérateur

```python
# Exemple : Itérable vs itérateur.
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

Un itérateur est son propre itérateur : `__iter__` renvoie `self`.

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

## 6. Générateurs

Un générateur est une fonction contenant `yield`. Il produit un itérateur.

```python
# Exemple : Générateurs.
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

Le générateur suspend son exécution à chaque `yield` et la reprend au `next()`
suivant.

```python
# Exemple : Générateurs.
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

## 7. Expression génératrice

Comme une compréhension, mais entre parenthèses, et paresseuse :

```python
# Exemple : Expression génératrice.
carres = (n * n for n in range(5))
print(carres)
print(list(carres))
```

**Sortie attendue** (adresse variable)

```text
<generator object <genexpr> at 0x...>
[0, 1, 4, 9, 16]
```

Une expression génératrice ne crée pas de liste en mémoire. Très utile pour
`sum`, `max`, `any`, `all`.

```python
# Exemple : Expression génératrice.
print(sum(n * n for n in range(1, 4)))
```

**Sortie attendue**

```text
14
```

## 8. `yield from`

Délègue à un autre itérable :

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

## 10. Quand utiliser un générateur ?

- Traiter de gros fichiers ligne par ligne.
- Produire une séquence potentiellement infinie.
- Économiser la mémoire.
- Chaîner des traitements.

Attention : un générateur ne peut être parcouru qu'une fois. Si vous devez
itérer plusieurs fois, matérialisez une liste.

## 11. Pièges

1. Un itérateur épuisé renvoie `StopIteration`.
2. `list(generator)` consomme le générateur.
3. `itertools.count()` est infini : utilisez `islice`.
4. `groupby` exige des clés consécutives.
5. Ne levez pas `StopIteration` manuellement dans une fonction génératrice pour
   signaler une erreur métier (depuis Python 3.7, cela devient
   `RuntimeError`).

## Points clés

- Un itérable fournit un itérateur ; un itérateur produit des valeurs.
- `iter()` et `next()` implémentent le protocole.
- `yield` crée un générateur paresseux et à usage unique.
- Les expressions génératrices évitent les listes intermédiaires.
- `itertools` fournit des itérateurs puissants.
- Limitez toujours les itérateurs infinis.

## Exercices

1. Créer un itérateur qui renvoie les carrés jusqu'à un maximum.
2. Écrire un générateur de lignes non vides d'une liste.
3. Utiliser `itertools.chain` pour concaténer trois itérables.
4. Générer les combinaisons de deux lettres parmi quatre.
5. Montrer qu'un générateur épuisé ne produit plus rien.
