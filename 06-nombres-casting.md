# Chapitre 06 — Nombres et conversion de type

## Objectifs

- Maîtriser `int`, `float` et `complex`.
- Comprendre la précision des flottants et quand utiliser `decimal`.
- Connaître les règles de conversion (`int()`, `float()`, `str()`, `bool()`).
- Éviter les pièges d'arrondi et de division.

---

## 1. Les trois types numériques

```python
# Exemple : Les trois types numériques.
entier = 42
flottant = 3.14
complexe = 2 + 3j

print(type(entier))
print(type(flottant))
print(type(complexe))
```

**Sortie attendue**

```text
<class 'int'>
<class 'float'>
<class 'complex'>
```

## 2. Les entiers `int`

En Python 3, un `int` a une taille arbitraire (limitée par la mémoire) :

```python
# Exemple : Les entiers int.
grand = 10 ** 100
print(grand)
print(len(str(grand)))
```

**Sortie attendue**

```text
10000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000
101
```

Contrairement à C ou Java, pas de débordement silencieux.

On peut écrire les entiers avec des séparateurs `_` :

```python
# Exemple : Les entiers int.
population = 1_000_000
print(population)
```

**Sortie attendue**

```text
1000000
```

Bases :

```python
print(0b1010)   # binaire
print(0o17)     # octal
print(0xFF)     # hexadécimal
print(bin(10), oct(10), hex(10))
```

**Sortie attendue**

```text
10
15
255
0b1010 0o12 0xa
```

## 3. Les flottants `float`

Un `float` suit la norme IEEE 754 en double précision. Conséquence : certains
nombres décimaux ne sont pas représentables exactement.

```python
# Exemple : Les flottants float.
print(0.1 + 0.2)
print(0.1 + 0.2 == 0.3)
```

**Sortie attendue**

```text
0.30000000000000004
False
```

Pour comparer des flottants, on utilise une tolérance :

```python
# Exemple : Les flottants float.
import math

print(math.isclose(0.1 + 0.2, 0.3))
```

**Sortie attendue**

```text
True
```

Notation scientifique :

```python
# Exemple : Les flottants float.
print(35e3)
print(12E4)
print(1.5e-4)
```

**Sortie attendue**

```text
35000.0
120000.0
0.00015
```

Valeurs spéciales :

```python
# Exemple : Les flottants float.
print(float("inf"))
print(float("-inf"))
print(float("nan"))
print(float("nan") == float("nan"))
```

**Sortie attendue**

```text
inf
-inf
nan
False
```

`nan` n'est jamais égal à lui-même. Utilisez `math.isnan()`.

## 4. Les complexes `complex`

```python
# Exemple : Les complexes complex.
z = 3 + 4j
print(z.real)
print(z.imag)
print(abs(z))
```

**Sortie attendue**

```text
3.0
4.0
5.0
```

`abs(z)` calcule le module (norme). Les complexes servent surtout au calcul
scientifique.

## 5. Opérateurs numériques

```python
a = 7
b = 2

print(a + b)    # 9
print(a - b)    # 5
print(a * b)    # 14
print(a / b)    # 3.5  (division réelle)
print(a // b)   # 3    (division entière)
print(a % b)    # 1    (reste)
print(a ** b)   # 49   (puissance)
```

**Sortie attendue**

```text
9
5
14
3.5
3
1
49
```

`//` et `%` avec des négatifs :

```python
# Exemple : Opérateurs numériques.
print(-7 // 2)
print(-7 % 2)
```

**Sortie attendue**

```text
-4
1
```

Python arrondit la division entière vers moins l'infini. La relation
`a == (a // b) * b + (a % b)` reste vraie.

`divmod()` renvoie le quotient et le reste :

```python
# Exemple : Opérateurs numériques.
print(divmod(7, 2))
```

**Sortie attendue**

```text
(3, 1)
```

## 6. Précision décimale : `decimal`

Pour les calculs financiers, `float` est inadapté. `decimal` travaille en base
10 :

```python
# Exemple : Précision décimale : decimal.
from decimal import Decimal

print(Decimal("0.1") + Decimal("0.2"))
print(Decimal("0.1") + Decimal("0.2") == Decimal("0.3"))
```

**Sortie attendue**

```text
0.3
True
```

Important : créer le `Decimal` depuis une **chaîne**, pas depuis un `float` :

```python
# Exemple : Précision décimale : decimal.
print(Decimal(0.1))
```

**Sortie attendue**

```text
0.1000000000000000055511151231257827021181583404541015625
```

## 7. Fractions exactes : `fractions`

```python
# Exemple : Fractions exactes : fractions.
from fractions import Fraction

print(Fraction(1, 3) + Fraction(1, 6))
```

**Sortie attendue**

```text
1/2
```

Utile pour des rapports exacts, moins performant que `float`.

## 8. Conversion de type (casting)

### Vers `int`

```python
# Exemple : Vers int.
print(int(2.8))
print(int(-2.8))
print(int("42"))
print(int(True))
```

**Sortie attendue**

```text
2
-2
42
1
```

`int()` tronque vers zéro, il n'arrondit pas.

### Vers `float`

```python
# Exemple : Vers float.
print(float(3))
print(float("3.5"))
print(float(True))
```

**Sortie attendue**

```text
3.0
3.5
1.0
```

### Vers `str`

```python
# Exemple : Vers str.
print(str(3.0))
print(str(True))
print(str(None))
```

**Sortie attendue**

```text
3.0
True
None
```

### Vers `bool`

```python
# Exemple : Vers bool.
print(bool(0))
print(bool(1))
print(bool(""))
print(bool("0"))
print(bool([]))
print(bool([0]))
```

**Sortie attendue**

```text
False
True
False
True
False
True
```

`"0"` est une chaîne non vide : elle est vraie. Toute valeur non vide ou non
nulle est vraie (voir chapitre 08).

## 9. Arrondi

```python
# Exemple : Arrondi.
print(round(2.4))
print(round(2.6))
print(round(2.5))
print(round(3.5))
print(round(2.675, 2))
```

**Sortie attendue**

```text
2
3
2
4
2.67
```

`round()` utilise l'arrondi « au pair » (banker's rounding) pour les valeurs
exactement à mi-chemin, et la représentation binaire explique le `2.67`.

## 10. Erreurs de conversion

```python
# Exemple : Erreurs de conversion.
int("3.5")
```

```text
ValueError: invalid literal for int() with base 10: '3.5'
```

Il faut passer par `float` puis `int`, ou `int(float("3.5"))`.

```python
# Exemple : Erreurs de conversion.
float("abc")
```

```text
ValueError: could not convert string to float: 'abc'
```

Une chaîne invalide lève `ValueError` ; un type incompatible (par exemple
`int(None)`) lève `TypeError`. On les attrape avec `try` / `except`
(chapitre 25).

## 11. Conversion d'un complexe

```python
# Exemple : Conversion d'un complexe.
int(3 + 0j)
```

```text
TypeError: int() argument must be a string, a bytes-like object or a real number, not 'complex'
```

Il faut passer par `.real` si la partie imaginaire est nulle.

## Points clés

- `int` est de taille arbitraire ; pas de débordement.
- `float` suit IEEE 754 : `0.1 + 0.2 != 0.3`.
- Pour l'argent, utilisez `Decimal` construit depuis une chaîne.
- `int()` tronque vers zéro.
- `//` arrondit vers moins l'infini.
- `round()` peut surprendre à cause de la représentation binaire.
- Une chaîne invalide lève `ValueError` ; un type incompatible lève `TypeError`.

## Exercices

1. Calculer le reste et le quotient de `-17 // 5` et `-17 % 5`.
2. Comparer `Decimal` et `float` sur trois additions.
3. Convertir `"3.99"` en entier en arrondissant au plus proche (résultat
   attendu : `4`), puis expliquer pourquoi `int("3.99")` échoue.
4. Afficher la représentation binaire, octale et hexadécimale de `255`.
