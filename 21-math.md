# Chapitre 21 — Module `math`

## Objectifs

- Utiliser les fonctions mathématiques de la bibliothèque standard.
- Connaître les arrondis et les fonctions combinatoires.
- Gérer `inf`, `nan` et les comparaisons de flottants.
- Savoir quand préférer `decimal` ou NumPy.

---

## 1. Importer

```python
# Exemple : Importer.
import math
```

Le module `math` travaille avec des `float` (et parfois des `int`). Il ne gère
pas les nombres complexes : pour cela, utilisez `cmath`.

## 2. Arrondis

```python
# Exemple : Arrondis.
import math

print(math.ceil(2.3))
print(math.floor(2.7))
print(math.trunc(-2.7))
print(math.trunc(2.7))
```

**Sortie attendue**

```text
3
2
-2
2
```

- `ceil` arrondit vers le haut.
- `floor` arrondit vers le bas.
- `trunc` tronque vers zéro.

`round()` est une fonction intégrée, pas une fonction de `math`, et suit un
arrondi au pair.

## 3. Valeur absolue et signe

```python
# Exemple : Valeur absolue et signe.
import math

print(abs(-5))
print(math.fabs(-5.0))
print(math.copysign(3, -1))
```

**Sortie attendue**

```text
5
5.0
-3.0
```

`fabs` renvoie toujours un `float`. `copysign` applique le signe du second
argument.

## 4. Puissances et racines

```python
# Exemple : Puissances et racines.
import math

print(math.sqrt(25))
print(math.isqrt(17))
print(math.pow(2, 10))
print(2 ** 10)
```

**Sortie attendue**

```text
5.0
4
1024.0
1024
```

`math.pow` renvoie un `float`. `**` peut renvoyer un `int` exact. `isqrt` donne
la racine carrée entière.

## 5. Logarithmes et exponentielles

```python
# Exemple : Logarithmes et exponentielles.
import math

print(math.log(math.e))
print(math.log2(8))
print(math.log10(1000))
print(math.log(8, 2))
print(math.exp(0))
```

**Sortie attendue**

```text
1.0
3.0
3.0
3.0
1.0
```

`math.log(x)` est le logarithme népérien ; `math.log(x, base)` permet une autre
base.

## 6. Trigonométrie

```python
# Exemple : Trigonométrie.
import math

print(math.pi)
print(math.tau)
print(math.sin(0))
print(math.cos(0))
print(math.degrees(math.pi))
print(math.radians(180))
```

**Sortie attendue**

```text
3.141592653589793
6.283185307179586
0.0
1.0
180.0
3.141592653589793
```

Les fonctions trigonométriques travaillent en radians.

## 7. Combinatoire

```python
# Exemple : Combinatoire.
import math

print(math.factorial(5))
print(math.comb(5, 2))
print(math.perm(5, 2))
print(math.prod([2, 3, 4]))
```

**Sortie attendue**

```text
120
10
20
24
```

- `comb(n, k)` : combinaisons sans ordre.
- `perm(n, k)` : arrangements avec ordre.
- `prod` : produit des éléments.

## 8. PGCD et PPCM

```python
# Exemple : PGCD et PPCM.
import math

print(math.gcd(12, 18))
print(math.gcd(12, 18, 24))
print(math.lcm(4, 6))
```

**Sortie attendue**

```text
6
6
12
```

`gcd` et `lcm` acceptent plusieurs arguments en Python 3.9+.

## 9. Distance et hypoténuse

```python
# Exemple : Distance et hypoténuse.
import math

print(math.hypot(3, 4))
print(math.dist((0, 0), (3, 4)))
```

**Sortie attendue**

```text
5.0
5.0
```

`dist` calcule la distance euclidienne entre deux points de dimension quelconque.

## 10. Comparer des flottants

```python
# Exemple : Comparer des flottants.
import math

print(0.1 + 0.2 == 0.3)
print(math.isclose(0.1 + 0.2, 0.3))
print(math.isclose(1.0, 1.000000001, rel_tol=1e-6))
```

**Sortie attendue**

```text
False
True
True
```

`isclose` accepte `rel_tol` et `abs_tol` pour ajuster la tolérance.

## 11. `inf`, `nan` et valeurs spéciales

```python
# Exemple : inf, nan et valeurs spéciales.
import math

print(math.inf)
print(-math.inf)
print(math.nan)
print(math.isinf(math.inf))
print(math.isnan(math.nan))
print(math.isfinite(1.0))
```

**Sortie attendue**

```text
inf
-inf
nan
True
True
True
```

`nan` n'est égal à rien, pas même à lui-même. Testez avec `math.isnan`.

## 12. Somme compensée

```python
# Exemple : Somme compensée.
import math

print(sum([0.1] * 10))
print(math.fsum([0.1] * 10))
```

**Sortie attendue (Python 3.12)**

```text
1.0
1.0
```

Sur Python 3.12, `sum` utilise déjà une sommation compensée pour les flottants ;
sur Python 3.10 et 3.11, `sum([0.1] * 10)` renvoie `0.9999999999999999`.
`math.fsum` reste garanti et utile sur toutes les versions.

## 13. Module `random`

`random` ne fait pas partie de `math`, mais complète les besoins numériques.

```python
# Exemple : Module random.
import random

random.seed(0)
print(random.randint(1, 6))
print(random.choice(["pomme", "kiwi"]))
```

**Sortie attendue** (avec la graine 0)

```text
4
kiwi
```

`seed` rend les résultats reproductibles pendant les tests.

## 14. Quand ne pas utiliser `math`

- Calcul financier : utilisez `decimal`.
- Fractions exactes : utilisez `fractions`.
- Tableaux et calcul vectoriel : utilisez NumPy.
- Nombres complexes : utilisez `cmath`.

## Points clés

- `ceil`, `floor`, `trunc` arrondissent différemment.
- `sqrt` renvoie un float ; `isqrt` un entier.
- `comb` et `perm` couvrent la combinatoire.
- `gcd` et `lcm` acceptent plusieurs nombres.
- `isclose` compare des flottants.
- `nan` se teste avec `isnan`, jamais avec `==`.
- `fsum` réduit les erreurs d'accumulation.

## Exercices

1. Calculer l'hypoténuse d'un triangle rectangle.
2. Calculer le PGCD et le PPCM de trois nombres.
3. Vérifier qu'un nombre est premier avec une boucle et `isqrt`.
4. Comparer `sum` et `fsum` sur 1000 valeurs.
5. Calculer le nombre de combinaisons de 6 numéros parmi 49.
