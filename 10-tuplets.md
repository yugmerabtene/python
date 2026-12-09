# Chapitre 10 — Tuples

## Objectifs

- Créer des tuples, y compris à un seul élément.
- Comprendre l'immuabilité et ses conséquences.
- Maîtriser le déballage et les retours multiples.
- Savoir quand préférer un tuple à une liste.

---

## 1. Créer un tuple

Un tuple est une séquence **ordonnée** et **immuable**, généralement écrite
entre parenthèses. C'est la virgule qui crée le tuple, pas les parenthèses.

```python
vide = ()
nombres = (1, 2, 3)
mixte = (1, "deux", 3.0)

# Les parenthèses sont optionnelles
sans_parentheses = 1, 2, 3

print(nombres)
print(type(sans_parentheses))
```

**Sortie attendue**

```text
(1, 2, 3)
<class 'tuple'>
```

## 2. Le tuple à un élément

La virgule est obligatoire :

```python
# Exemple : Le tuple à un élément.
pas_un_tuple = (42)
un_tuple = (42,)

print(type(pas_un_tuple))
print(type(un_tuple))
```

**Sortie attendue**

```text
<class 'int'>
<class 'tuple'>
```

C'est l'un des pièges les plus fréquents.

## 3. Immuabilité

```python
# Exemple : Immuabilité.
t = (1, 2, 3)
t[0] = 10
```

```text
TypeError: 'tuple' object does not support item assignment
```

On ne peut pas ajouter ni supprimer d'élément. Une « modification » crée un
nouveau tuple :

```python
# Exemple : Immuabilité.
t = (1, 2, 3)
u = t + (4,)
print(u)
```

**Sortie attendue**

```text
(1, 2, 3, 4)
```

Attention : un tuple peut contenir des objets mutables.

```python
# Exemple : Immuabilité.
t = ([1], [2])
t[0].append(99)
print(t)
```

**Sortie attendue**

```text
([1, 99], [2])
```

Le tuple est immuable, mais les objets qu'il contient ne le sont pas forcément.

## 4. Accès et slicing

```python
# Exemple : Accès et slicing.
t = ("a", "b", "c", "d")
print(t[0])
print(t[-1])
print(t[1:3])
print(t[::-1])
```

**Sortie attendue**

```text
a
d
('b', 'c')
('d', 'c', 'b', 'a')
```

## 5. Déballage

```python
# Exemple : Déballage.
coordonnees = (3, 5)
x, y = coordonnees
print(x, y)
```

**Sortie attendue**

```text
3 5
```

Avec étoile :

```python
# Exemple : Déballage.
premier, *milieu, dernier = (1, 2, 3, 4, 5)
print(premier)
print(milieu)
print(dernier)
```

**Sortie attendue**

```text
1
[2, 3, 4]
5
```

Note : `milieu` est une **liste**, même lorsqu'on déballe un tuple.

Sans `*`, le nombre d'éléments doit correspondre, sinon `ValueError`. Avec `*`,
l'étoile absorbe le reste.

## 6. Retour multiple de fonction

Le tuple est le mécanisme naturel pour renvoyer plusieurs valeurs :

```python
# Exemple : Retour multiple de fonction.
def min_max(valeurs):
    return min(valeurs), max(valeurs)


petit, grand = min_max([4, 1, 9])
print(petit, grand)
print(min_max([4, 1, 9]))
```

**Sortie attendue**

```text
1 9
(1, 9)
```

## 7. Méthodes disponibles

Un tuple possède peu de méthodes, car il est immuable :

```python
# Exemple : Méthodes disponibles.
t = (1, 2, 2, 3)
print(t.count(2))
print(t.index(2))
```

**Sortie attendue**

```text
2
1
```

## 8. Tuple comme clé de dictionnaire

Un tuple hashable peut servir de clé :

```python
# Exemple : Tuple comme clé de dictionnaire.
distances = {(0, 0): 0, (1, 2): 5}
print(distances[(1, 2)])
```

**Sortie attendue**

```text
5
```

Une liste ne peut pas être clé, car elle est mutable et non hashable.

## 9. Pourquoi utiliser un tuple ?

- Représenter un enregistrement fixe : `(nom, prénom, âge)`.
- Renvoyer plusieurs valeurs.
- Utiliser une clé composite de dictionnaire.
- Garantir qu'une séquence ne sera pas modifiée.
- Économiser de la mémoire par rapport à une liste (léger avantage).

Comparaison :

| Critère | Liste | Tuple |
|---------|-------|-------|
| Mutabilité | oui | non |
| Syntaxe | `[1, 2]` | `(1, 2)` |
| Hashable | non | oui si éléments hashables |
| Usage | collection variable | enregistrement fixe |

## 10. Convertir

```python
# Exemple : Convertir.
print(tuple([1, 2, 3]))
print(list((1, 2, 3)))
```

**Sortie attendue**

```text
(1, 2, 3)
[1, 2, 3]
```

## 11. `namedtuple` (bonus)

La bibliothèque standard fournit des tuples nommés, plus lisibles qu'un tuple
positionnel :

```python
# Exemple : namedtuple (bonus).
from collections import namedtuple

Point = namedtuple("Point", ["x", "y"])
p = Point(3, 5)

print(p)
print(p.x, p.y)
print(p[0])
```

**Sortie attendue**

```text
Point(x=3, y=5)
3 5
3
```

Un `namedtuple` reste un tuple : il est immuable et hashable si tous ses
éléments le sont.

## 12. Pièges

1. `(42)` n'est pas un tuple ; `(42,)` oui.
2. Un tuple contenant une liste n'est pas entièrement immuable.
3. Le déballage avec `*` produit une liste.
4. Les parenthèses ne suffisent pas toujours : `(1, 2) + (3,)` crée un nouveau
   tuple, il ne modifie pas l'original.

## Points clés

- Un tuple est ordonné et immuable.
- La virgule fait le tuple : `(42,)`.
- On peut déballer et utiliser `*` pour le reste.
- Un tuple hashable peut être clé de dictionnaire.
- Les objets mutables contenus dans un tuple restent mutables.
- `namedtuple` ajoute des noms aux positions.

## Exercices

1. Créer un tuple à un élément et vérifier son type.
2. Déballer un tuple de cinq valeurs avec une étoile au milieu.
3. Utiliser un tuple comme clé de dictionnaire.
4. Écrire une fonction qui renvoie le min, le max et la moyenne d'une liste.
