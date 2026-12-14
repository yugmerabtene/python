# Chapitre 09 — Listes

## Objectifs

- Créer, indexer et découper des listes.
- Maîtriser les méthodes de modification et de tri.
- Comprendre les copies superficielles et profondes.
- Utiliser les list comprehensions et connaître les coûts.

---

## 1. Créer une liste

Une liste est une séquence **ordonnée** et **mutable**, délimitée par des
crochets. Elle peut contenir des types hétérogènes.

```python
# Exemple : Créer une liste.
vide = []
nombres = [1, 2, 3]
mixte = [1, "deux", 3.0, True, None, [4, 5]]

print(nombres)
print(len(mixte))
print(list("abc"))
```

**Sortie attendue**

```text
[1, 2, 3]
6
['a', 'b', 'c']
```

## 2. Accès et slicing

```python
# Exemple : Accès et slicing.
fruits = ["pomme", "banane", "cerise", "datte"]
print(fruits[0])
print(fruits[-1])
print(fruits[1:3])
print(fruits[::2])
print(fruits[::-1])
```

**Sortie attendue**

```text
pomme
datte
['banane', 'cerise']
['pomme', 'cerise']
['datte', 'cerise', 'banane', 'pomme']
```

## 3. Modifier une liste

```python
# Exemple : Modifier une liste.
fruits = ["pomme", "banane", "cerise"]
fruits[1] = "kiwi"
print(fruits)

fruits[1:2] = ["mangue", "ananas"]
print(fruits)
```

**Sortie attendue**

```text
['pomme', 'kiwi', 'cerise']
['pomme', 'mangue', 'ananas', 'cerise']
```

L'affectation de slice peut changer la longueur de la liste.

## 4. Ajouter des éléments

```python
# Exemple : Ajouter des éléments.
liste = [1, 2]
liste.append(3)
liste.extend([4, 5])
liste.insert(0, 0)
print(liste)
```

**Sortie attendue**

```text
[0, 1, 2, 3, 4, 5]
```

- `append(x)` ajoute `x` comme **un seul** élément.
- `extend(iterable)` ajoute chaque élément.
- `insert(i, x)` insère à l'indice `i`.

Piège classique :

```python
# Exemple : Ajouter des éléments.
a = [1, 2]
a.append([3, 4])
print(a)

b = [1, 2]
b.extend([3, 4])
print(b)
```

**Sortie attendue**

```text
[1, 2, [3, 4]]
[1, 2, 3, 4]
```

## 5. Supprimer des éléments

```python
# Exemple : Supprimer des éléments.
liste = ["a", "b", "c", "b"]

liste.remove("b")
print(liste)

dernier = liste.pop()
print(dernier, liste)

premier = liste.pop(0)
print(premier, liste)
```

**Sortie attendue**

```text
['a', 'c', 'b']
b ['a', 'c']
a ['c']
```

- `remove(x)` supprime la **première** occurrence ; `ValueError` si absent.
- `pop()` retire le dernier ; `pop(i)` retire à l'indice `i`.
- `del liste[i]` retire par indice.
- `clear()` vide la liste.

```python
# Exemple : Supprimer des éléments.
liste = [1, 2, 3]
del liste[1]
print(liste)
liste.clear()
print(liste)
```

**Sortie attendue**

```text
[1, 3]
[]
```

## 6. Rechercher

```python
# Exemple : Rechercher.
liste = ["a", "b", "c", "b"]
print(liste.index("b"))
print(liste.count("b"))
print("c" in liste)
```

**Sortie attendue**

```text
1
2
True
```

`index()` lève `ValueError` si l'élément est absent.

## 7. Trier

`sort()` trie **sur place** et renvoie `None`. `sorted()` renvoie une nouvelle
liste.

```python
# Exemple : Trier.
nombres = [3, 1, 2]
resultat = nombres.sort()
print(resultat)
print(nombres)

copie = sorted([3, 1, 2])
print(copie)
```

**Sortie attendue**

```text
None
[1, 2, 3]
[1, 2, 3]
```

Tri décroissant et clé de tri :

```python
# Exemple : Trier.
mots = ["banane", "kiwi", "ananas"]
print(sorted(mots))
print(sorted(mots, key=len))
print(sorted(mots, reverse=True))
```

**Sortie attendue**

```text
['ananas', 'banane', 'kiwi']
['kiwi', 'banane', 'ananas']
['kiwi', 'banane', 'ananas']
```

Le tri est **stable** : les éléments égaux selon la clé conservent leur ordre
relatif.

En Python 3, trier des types incompatibles lève `TypeError` :

```python
# Exemple : Trier.
sorted([1, "a"])
```

```text
TypeError: '<' not supported between instances of 'str' and 'int'
```

Inverser l'ordre d'une liste :

```python
# Exemple : Trier.
liste = [1, 2, 3]
liste.reverse()
print(liste)
```

**Sortie attendue**

```text
[3, 2, 1]
```

## 8. Copier une liste

```python
# Exemple : Copier une liste.
a = [1, 2, 3]
b = a.copy()
b.append(4)

print(a)
print(b)
print(a is b)
```

**Sortie attendue**

```text
[1, 2, 3]
[1, 2, 3, 4]
False
```

La copie est **superficielle** : les objets imbriqués restent partagés.

```python
# Exemple : Copier une liste.
a = [[1], [2]]
b = a.copy()
b[0].append(99)

print(a)
print(b)
```

**Sortie attendue**

```text
[[1, 99], [2]]
[[1, 99], [2]]
```

Pour une copie profonde :

```python
# Exemple : Copier une liste.
import copy

a = [[1], [2]]
b = copy.deepcopy(a)
b[0].append(99)
print(a)
print(b)
```

**Sortie attendue**

```text
[[1], [2]]
[[1, 99], [2]]
```

## 9. Concaténer et répéter

```python
# Exemple : Concaténer et répéter.
print([1, 2] + [3, 4])
print([0] * 3)
```

**Sortie attendue**

```text
[1, 2, 3, 4]
[0, 0, 0]
```

Piège de la répétition d'objets mutables :

```python
# Exemple : Concaténer et répéter.
grille = [[0] * 3] * 3
grille[0][0] = 1
print(grille)
```

**Sortie attendue**

```text
[[1, 0, 0], [1, 0, 0], [1, 0, 0]]
```

Les trois lignes référencent la même liste. Il faut écrire :

```python
# Exemple : Concaténer et répéter.
grille = [[0] * 3 for _ in range(3)]
grille[0][0] = 1
print(grille)
```

**Sortie attendue**

```text
[[1, 0, 0], [0, 0, 0], [0, 0, 0]]
```

## 10. List comprehensions

```python
# Exemple : List comprehensions.
carres = [n * n for n in range(5)]
print(carres)

pairs = [n for n in range(10) if n % 2 == 0]
print(pairs)

paires = [(x, y) for x in range(2) for y in range(2)]
print(paires)
```

**Sortie attendue**

```text
[0, 1, 4, 9, 16]
[0, 2, 4, 6, 8]
[(0, 0), (0, 1), (1, 0), (1, 1)]
```

Une compréhension est préférable à une boucle `append` pour construire une
liste. Au-delà de deux `for`, la lisibilité justifie une boucle classique.

## 11. Parcourir une liste

```python
# Exemple : Parcourir une liste.
fruits = ["pomme", "kiwi"]
for fruit in fruits:
    print(fruit)

for i, fruit in enumerate(fruits):
    print(i, fruit)
```

**Sortie attendue**

```text
pomme
kiwi
0 pomme
1 kiwi
```

Ne modifiez pas une liste pendant que vous la parcourez. Une suppression décale
les éléments suivants, et la boucle peut en sauter un. Exemple :

```python
# Exemple : Parcourir une liste.
liste = [1, 2, 3]
for x in liste:
    if x == 2:
        liste.remove(x)
print(liste)
```

**Sortie attendue**

```text
[1, 3]
```

Ici le résultat est correct, mais il dépend des positions. Avec `[2, 4, 6]`, un
code analogue qui teste `x % 2 == 0` laisse `[4]` :

```python
# Exemple : Parcourir une liste.
liste = [2, 4, 6]
for x in liste:
    if x % 2 == 0:
        liste.remove(x)
print(liste)
```

**Sortie attendue**

```text
[4]
```

Pour un comportement fiable, parcourez une copie ou construisez une nouvelle
liste :

```python
# Exemple : Parcourir une liste.
liste = [x for x in [2, 4, 6] if x % 2 != 0]
print(liste)
```

**Sortie attendue**

```text
[]
```

Le chapitre 15 détaille le déroulé pas à pas.

## 12. Coûts des opérations

| Opération | Complexité moyenne |
|-----------|--------------------|
| `append`, `pop()` en fin | O(1) |
| `insert(i)`, `pop(i)` | O(n) |
| recherche (`in`, `index`) | O(n) |
| `sort` | O(n log n) |
| accès par indice | O(1) |

Accoler des chaînes ou des listes en boucle avec `+` est coûteux. Utilisez
`extend` ou `join`.

## Projet — le distributeur

Le catalogue est une liste de dictionnaires.

```python
# Catalogue simplifié : une liste de dictionnaires.
catalogue = [
    {"nom": "Café", "prix": 150},
    {"nom": "Snack", "prix": 200},
]

# On parcourt chaque produit et on affiche son prix en euros.
for produit in catalogue:
    print(f"{produit['nom']} : {produit['prix'] / 100:.2f} €")
```

**Sortie attendue**

```text
Café : 1.50 €
Snack : 2.00 €
```

Parcourir une liste de dictionnaires est le schéma le plus courant pour afficher
des données structurées.

## Points clés

- Les listes sont ordonnées et mutables.
- `append` ajoute un élément, `extend` ajoute plusieurs.
- `sort()` modifie sur place et renvoie `None`.
- `copy()` est superficiel ; `deepcopy()` est profond.
- `[[0] * n] * m` partage les lignes : à éviter.
- La list comprehension remplace souvent une boucle `append`.

## Exercices

1. Créer une liste des carrés des nombres pairs de 0 à 20.
2. Trier une liste de mots par longueur puis alphabétiquement.
3. Copier une liste de listes et montrer la différence entre copie
   superficielle et profonde.
4. Supprimer tous les doublons en conservant l'ordre.
