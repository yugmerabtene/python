# Chapitre 11 — Ensembles

## Objectifs

- Créer des ensembles et éliminer les doublons.
- Maîtriser les opérations ensemblistes.
- Distinguer `set` et `frozenset`.
- Connaître les contraintes d'utilisation.

---

## 1. Créer un ensemble

Un ensemble est une collection **non ordonnée** d'éléments **uniques**.

```python
# Exemple : Créer un ensemble.
nombres = {1, 2, 3}
depuis_liste = set([1, 2, 2, 3])
vide = set()

print(nombres)
print(depuis_liste)
print(type(vide))
```

**Sortie attendue** (l'ordre peut varier)

```text
{1, 2, 3}
{1, 2, 3}
<class 'set'>
```

Piège : `{}` crée un **dictionnaire** vide, pas un ensemble vide. Utilisez
`set()`.

```python
# Exemple : Créer un ensemble.
print(type({}))
print(type(set()))
```

**Sortie attendue**

```text
<class 'dict'>
<class 'set'>
```

## 2. Unicité

```python
# Exemple : Unicité.
lettres = set("banane")
print(sorted(lettres))
```

**Sortie attendue**

```text
['a', 'b', 'e', 'n']
```

`sorted()` est utilisé pour afficher un ordre stable, car un ensemble n'est pas
ordonné.

## 3. Ajouter et supprimer

```python
# Exemple : Ajouter et supprimer.
s = {1, 2}
s.add(3)
s.update([3, 4, 5])
print(s)

s.discard(99)
s.remove(1)
print(s)
```

**Sortie attendue**

```text
{1, 2, 3, 4, 5}
{2, 3, 4, 5}
```

- `add(x)` ajoute un élément.
- `update(iterable)` ajoute plusieurs éléments.
- `discard(x)` ne fait rien si absent.
- `remove(x)` lève `KeyError` si absent.
- `pop()` retire un élément **arbitraire**.
- `clear()` vide l'ensemble.

## 4. Opérations ensemblistes

```python
# Exemple : Opérations ensemblistes.
a = {1, 2, 3}
b = {3, 4, 5}

print(a | b)
print(a & b)
print(a - b)
print(a ^ b)
```

**Sortie attendue** (l'ordre peut varier)

```text
{1, 2, 3, 4, 5}
{3}
{1, 2}
{1, 2, 4, 5}
```

| Opérateur | Méthode | Sens |
|-----------|---------|------|
| `\|` | `union()` | éléments présents dans l'un ou l'autre |
| `&` | `intersection()` | éléments présents dans les deux |
| `-` | `difference()` | éléments de `a` absents de `b` |
| `^` | `symmetric_difference()` | éléments présents dans un seul |

Les variantes `_update` modifient l'ensemble de gauche :

```python
# Exemple : Opérations ensemblistes.
a = {1, 2, 3}
a |= {4}
a &= {2, 3, 4}
print(a)
```

**Sortie attendue**

```text
{2, 3, 4}
```

## 5. Sous-ensembles et sur-ensembles

```python
# Exemple : Sous-ensembles et sur-ensembles.
a = {1, 2}
b = {1, 2, 3}

print(a < b)
print(a <= a)
print(b > a)
print(a.isdisjoint({9, 10}))
print({1, 2}.issubset(b))
print(b.issuperset({1, 2}))
```

**Sortie attendue**

```text
True
True
True
True
True
True
```

`<` signifie « sous-ensemble strict » ; `<=` autorise l'égalité.

## 6. `frozenset`

Un `frozenset` est un ensemble **immuable** et hashable. Il peut donc servir de
clé de dictionnaire ou d'élément d'un autre ensemble.

```python
# Exemple : frozenset.
f = frozenset([1, 2, 3])
print(f)

d = {f: "valeur"}
print(d[f])
```

**Sortie attendue**

```text
frozenset({1, 2, 3})
valeur
```

Un `set` classique ne peut pas être clé :

```python
# Exemple : frozenset.
d = {{1, 2}: "x"}
```

```text
TypeError: unhashable type: 'set'
```

## 7. Éléments autorisés

Les éléments doivent être **hashables** : leur valeur doit rester stable, ce qui
impose en pratique des objets immuables. Un tuple d'immuables convient ; une
liste non.

```python
# Exemple : Éléments autorisés.
s = {(1, 2), (3, 4)}
print(s)

s = {[1, 2]}
```

**Sortie attendue**

```text
{(1, 2), (3, 4)}
```

puis

```text
TypeError: unhashable type: 'list'
```

## 8. Appartenance rapide

La recherche dans un ensemble est en moyenne O(1), contre O(n) pour une liste :

```python
# Exemple : Appartenance rapide.
grand = set(range(1_000_000))
print(999_999 in grand)
```

**Sortie attendue**

```text
True
```

C'est l'un des intérêts majeurs des ensembles pour les tests d'appartenance
répétés.

## 9. Parcourir un ensemble

```python
# Exemple : Parcourir un ensemble.
for x in {3, 1, 2}:
    print(x)
```

L'ordre d'affichage n'est pas garanti. Si un ordre est nécessaire, triez ou
utilisez une liste.

## 10. Dédupliquer en conservant l'ordre

Un `set` ne conserve pas l'ordre. Pour dédupliquer une séquence en gardant
l'ordre d'apparition, utilisez un dictionnaire :

```python
# Exemple : Dédupliquer en conservant l'ordre.
def uniques(seq):
    return list(dict.fromkeys(seq))


print(uniques(["b", "a", "b", "c", "a"]))
```

**Sortie attendue**

```text
['b', 'a', 'c']
```

Depuis Python 3.7, un dictionnaire conserve l'ordre d'insertion. `dict.fromkeys`
élimine les doublons.

## 11. Compréhensions d'ensemble

```python
# Exemple : Compréhensions d'ensemble.
carres = {n * n for n in range(5)}
print(sorted(carres))
```

**Sortie attendue**

```text
[0, 1, 4, 9, 16]
```

## 12. Pièges

1. `{}` est un dict, pas un set.
2. Un ensemble ne s'indexe pas : `s[0]` lève `TypeError`.
3. L'ordre d'itération n'est pas garanti.
4. `remove()` lève `KeyError`, `discard()` non.
5. Un `set` n'est pas hashable ; `frozenset` l'est.
6. Les éléments d'un ensemble doivent être hashables.

## Points clés

- Un ensemble élimine les doublons.
- `set()` crée un ensemble vide ; `{}` crée un dictionnaire.
- `|`, `&`, `-`, `^` réalisent union, intersection, différence et différence
  symétrique.
- L'appartenance est en moyenne O(1).
- `frozenset` est immuable et hashable.
- Pour dédupliquer en gardant l'ordre, utilisez `dict.fromkeys`.

## Exercices

1. Éliminer les doublons d'une liste de mots.
2. Calculer les mots communs et les mots propres à deux textes.
3. Vérifier qu'un ensemble est un sous-ensemble d'un autre.
4. Utiliser un `frozenset` comme clé de dictionnaire.
