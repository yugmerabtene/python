# Chapitre 17 — Tableaux (`array`)

## Objectifs

- Distinguer une liste d'un tableau typé.
- Créer et manipuler des `array` de la bibliothèque standard.
- Comprendre l'empreinte mémoire et les cas d'usage.
- Connaître les limites par rapport à NumPy.

---

## 1. Liste ou tableau ?

Une liste Python est un tableau de **références** vers des objets. Un `array`
du module `array` stocke des **valeurs brutes** d'un seul type.

```python
# Exemple : Liste ou tableau.
import array

nombres = array.array("i", [1, 2, 3])
print(nombres)
print(nombres.typecode)
```

**Sortie attendue**

```text
array('i', [1, 2, 3])
i
```

Avantages :

- mémoire compacte ; pas d'objet Python par élément ;
- accès rapide et prévisible ;
- interopérabilité avec des données binaires.

Inconvénient : un seul type d'élément, opérations plus limitées qu'une liste.

## 2. Codes de type

| Code | Type C | Taille (octets) |
|------|--------|-----------------|
| `b` | signed char | 1 |
| `B` | unsigned char | 1 |
| `h` | signed short | 2 |
| `H` | unsigned short | 2 |
| `i` | signed int | 4 (souvent) |
| `I` | unsigned int | 4 |
| `l` | signed long | 4 ou 8 |
| `f` | float | 4 |
| `d` | double | 8 |

La taille exacte dépend de la plateforme. `itemsize` la donne :

```python
# Exemple : Codes de type.
import array

a = array.array("i", [1, 2, 3])
print(a.itemsize)
print(len(a))
```

**Sortie attendue**

```text
4
3
```

## 3. Créer un tableau

```python
# Exemple : Créer un tableau.
import array

a = array.array("i", [1, 2, 3])
b = array.array("f", [1.5, 2.5])
c = array.array("i", [0]) * 4

print(a)
print(b)
print(c)
```

**Sortie attendue**

```text
array('i', [1, 2, 3])
array('f', [1.5, 2.5])
array('i', [0, 0, 0, 0])
```

Un type incompatible lève `TypeError` :

```python
# Exemple : Créer un tableau.
array.array("i", [1, 2.5])
```

```text
TypeError: 'float' object cannot be interpreted as an integer
```

## 4. Accès et modification

```python
# Exemple : Accès et modification.
import array

a = array.array("i", [10, 20, 30])
print(a[0])
print(a[-1])
a[1] = 25
print(a)
print(a[0:2])
```

**Sortie attendue**

```text
10
30
array('i', [10, 25, 30])
array('i', [10, 25])
```

Le slicing d'un `array` renvoie un `array`, pas une liste.

## 5. Ajouter et insérer

```python
# Exemple : Ajouter et insérer.
import array

a = array.array("i", [1, 2])
a.append(3)
a.extend([4, 5])
a.insert(0, 0)
print(a)
```

**Sortie attendue**

```text
array('i', [0, 1, 2, 3, 4, 5])
```

`extend` accepte un iterable dont les éléments sont compatibles avec le type du
tableau ; ce n'est pas forcément un autre `array`.

## 6. Supprimer

```python
# Exemple : Supprimer.
import array

a = array.array("i", [1, 2, 2, 3])
a.remove(2)
print(a)
print(a.pop())
print(a)
```

**Sortie attendue**

```text
array('i', [1, 2, 3])
3
array('i', [1, 2])
```

- `remove(x)` retire la première occurrence ; `ValueError` si absent.
- `pop()` retire le dernier ; `pop(i)` retire à l'indice.
- `del a[i]` supprime par indice.

## 7. Rechercher

```python
# Exemple : Rechercher.
import array

a = array.array("i", [1, 2, 2, 3])
print(a.count(2))
print(a.index(3))
print(2 in a)
```

**Sortie attendue**

```text
2
3
True
```

## 8. Inverser et trier

```python
# Exemple : Inverser et trier.
import array

a = array.array("i", [3, 1, 2])
a.reverse()
print(a)
print(sorted(a))
```

**Sortie attendue**

```text
array('i', [2, 1, 3])
[1, 2, 3]
```

`array` ne possède pas de méthode `sort()`. `sorted()` renvoie une **liste**.

## 9. Conversion avec d'autres types

```python
# Exemple : Conversion avec d'autres types.
import array

a = array.array("i", [1, 2, 3])
print(a.tolist())
print(array.array("i", (4, 5)).tolist())
```

**Sortie attendue**

```text
[1, 2, 3]
[4, 5]
```

## 10. Représentation binaire

```python
# Exemple : Représentation binaire.
import array

a = array.array("i", [1, 2])
print(a.tobytes())
print(a.buffer_info()[1])
```

**Sortie attendue** (dépend de l'ordre des octets)

```text
b'\x01\x00\x00\x00\x02\x00\x00\x00'
2
```

`tobytes()` produit les octets bruts. `frombytes()` fait l'inverse :

```python
# Exemple : Représentation binaire.
import array

brut = array.array("i", [7]).tobytes()
b = array.array("i")
b.frombytes(brut)
print(b)
```

**Sortie attendue**

```text
array('i', [7])
```

## 11. Fichiers binaires

```python
# Exemple : Fichiers binaires.
import array

a = array.array("i", [1, 2, 3])
a.tofile(open("data.bin", "wb"))

b = array.array("i")
with open("data.bin", "rb") as f:
    b.fromfile(f, 3)

print(b)
```

**Sortie attendue**

```text
array('i', [1, 2, 3])
```

Ces méthodes sont utiles pour des formats binaires simples, mais dépendent de la
plateforme (taille et ordre des octets).

## 12. Comparaison avec une liste

```python
# Exemple : Comparaison avec une liste.
import array
import sys

liste = [1, 2, 3, 4, 5]
tab = array.array("i", [1, 2, 3, 4, 5])

print(sys.getsizeof(liste))
print(sys.getsizeof(tab))
```

Les valeurs exactes varient, mais le tableau est plus compact. Sur de gros
volumes, l'écart devient important.

## 13. Quand utiliser `array` ?

- Stockage compact de nombres de même type.
- Lecture/écriture de données binaires simples.
- Interfaçage bas niveau.
- Situations où une liste coûterait trop de mémoire.

Pour du calcul vectoriel, du broadcasting et de la performance numérique,
utilisez **NumPy**. Pour des collections hétérogènes ou riches en méthodes,
utilisez une **liste**.

## 14. Pièges

1. `array` n'accepte qu'un type.
2. Pas de `sort()` intégré ; `sorted()` renvoie une liste.
3. La taille des types dépend de la plateforme.
4. `tobytes()` dépend de l'ordre des octets (endianness).
5. Un `array` n'est pas interchangeable avec une liste pour `json.dumps()`.

## Points clés

- `array` stocke des valeurs brutes d'un seul type.
- Le code de type (`i`, `f`, `d`, ...) fixe le format.
- Plus compact qu'une liste, mais moins flexible.
- `tobytes()` / `frombytes()` manipulent la représentation binaire.
- Pour le calcul numérique, NumPy est l'outil adapté.

## Exercices

1. Créer un `array` de flottants et calculer sa moyenne.
2. Convertir une liste en `array`, puis revenir à une liste.
3. Lire et écrire un petit fichier binaire avec `tofile` / `fromfile`.
4. Comparer l'empreinte mémoire d'une liste et d'un `array` de 1000 entiers.
