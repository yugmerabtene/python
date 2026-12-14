# Chapitre 08 — Booléens et opérateurs

## Objectifs

- Comprendre la véracité (truthiness) des valeurs.
- Maîtriser les opérateurs logiques et leur short-circuit evaluation.
- Distinguer opérateurs d'identité et d'appartenance.
- Connaître les opérateurs binaires et la précédence.

---

## 1. Les booléens

Deux valeurs : `True` et `False`.

```python
# Exemple : Les booléens.
actif = True
inactif = False
print(type(actif))
```

**Sortie attendue**

```text
<class 'bool'>
```

`bool` est une sous-classe de `int` : `True == 1` et `False == 0`.

## 2. Véracité des valeurs

Toute valeur peut être testée dans un contexte booléen. Sont **fausses** :

- `False`, `None`
- `0`, `0.0`, `0j`
- `""` (chaîne vide)
- `[]`, `()`, `{}`, `set()`
- objets dont `__bool__` renvoie `False` ou `__len__` renvoie `0`

Tout le reste est vrai, y compris `"0"`, `"False"` et `[0]`.

```python
# Exemple : Véracité des valeurs.
valeurs = [0, 1, "", "0", [], [0], None, "False"]
for v in valeurs:
    print(repr(v), bool(v))
```

**Sortie attendue**

```text
0 False
1 True
'' False
'0' True
[] False
[0] True
None False
'False' True
```

## 3. Opérateurs logiques `and`, `or`, `not`

`and` et `or` renvoient un **opérande**, pas forcément un booléen :

```python
# Exemple : Opérateurs logiques and, or, not.
print(0 or "défaut")
print("a" and "b")
print([] and "jamais")
print("x" or "y")
```

**Sortie attendue**

```text
défaut
b
[]
x
```

Règles :

- `a and b` : si `a` est faux, renvoie `a` ; sinon renvoie `b`.
- `a or b` : si `a` est vrai, renvoie `a` ; sinon renvoie `b`.
- `not a` : renvoie toujours un booléen.

## 4. Short-circuit evaluation (court-circuit)

`and` et `or` n'évaluent le second opérande que si nécessaire :

```python
# Exemple : Short-circuit evaluation (court-circuit).
def couteux():
    print("évalué")
    return True


print(False and couteux())
print(True or couteux())
print(True and couteux())
```

**Sortie attendue**

```text
False
True
évalué
True
```

C'est utilisé pour les valeurs par défaut :

```python
# Exemple : Short-circuit evaluation (court-circuit).
nom = ""
affiche = nom or "inconnu"
print(affiche)
```

**Sortie attendue**

```text
inconnu
```

Attention : `nom or "inconnu"` remplace aussi `"0"` ? Non, `"0"` est vrai.

## 5. `all()` et `any()`

```python
# Exemple : all() et any().
print(all([True, True, False]))
print(all([]))
print(any([False, False, True]))
print(any([]))
```

**Sortie attendue**

```text
False
True
True
False
```

`all([])` vaut `True` (vrai par vacuité). `any([])` vaut `False`.

## 6. Opérateurs de comparaison

```python
# Exemple : Opérateurs de comparaison.
print(3 == 3)
print(3 != 4)
print(3 > 2)
print(3 >= 3)
print(3 < 2)
print(3 <= 3)
```

**Sortie attendue**

```text
True
True
True
True
False
True
```

Chaînage :

```python
# Exemple : Opérateurs de comparaison.
x = 5
print(0 < x < 10)
```

**Sortie attendue**

```text
True
```

Cela équivaut à `0 < x and x < 10`, mais `x` n'est évalué qu'une fois.

## 7. Opérateurs arithmétiques

```python
# Exemple : Opérateurs arithmétiques.
print(7 + 2)
print(7 - 2)
print(7 * 2)
print(7 / 2)
print(7 // 2)
print(7 % 2)
print(7 ** 2)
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

## 8. Opérateurs d'affectation

```python
# Exemple : Opérateurs d'affectation.
x = 10
x += 5
print(x)
x -= 3
print(x)
x *= 2
print(x)
x //= 2
print(x)
```

**Sortie attendue**

```text
15
12
24
12
```

Opérateur morse `:=` (walrus, Python 3.8+) : affecte et renvoie la valeur dans
une expression.

```python
# Exemple : Opérateurs d'affectation.
if (n := 10) > 5:
    print(n)
```

**Sortie attendue**

```text
10
```

## 9. Opérateur ternaire

```python
# Exemple : Opérateur ternaire.
n = 7
print("pair" if n % 2 == 0 else "impair")
```

**Sortie attendue**

```text
impair
```

Forme générale : `valeur_si_vrai if condition else valeur_si_faux`.

## 10. Identité : `is`, `is not`

```python
# Exemple : Identité : is, is not.
a = [1, 2]
b = [1, 2]
print(a == b)
print(a is b)
print(a is not b)
```

**Sortie attendue**

```text
True
False
True
```

`is` compare les identités. À réserver à `None`, `True`, `False` et aux
sentinelles.

Piège d'implémentation : les petits entiers et certaines chaînes peuvent être
mutualisés. Ne vous fiez jamais à `is` pour comparer des valeurs.

```python
a = 256
b = 256
print(a is b)   # True (souvent)

a = 257
b = 257
print(a is b)   # résultat non garanti
```

## 11. Appartenance : `in`, `not in`

```python
# Exemple : Appartenance : in, not in.
print("a" in "chat")
print(2 in [1, 2, 3])
print("k" in {"k": 1})
print(4 not in (1, 2, 3))
```

**Sortie attendue**

```text
True
True
True
True
```

Pour un dictionnaire, `in` teste les **clés**, pas les valeurs.

## 12. Opérateurs binaires

Ils travaillent sur les bits des entiers :

```python
a = 6   # 110
b = 3   # 011
print(a & b)
print(a | b)
print(a ^ b)
print(~a)
print(a << 1)
print(a >> 1)
```

**Sortie attendue**

```text
2
7
5
-7
12
3
```

| Opérateur | Nom | Effet |
|-----------|-----|-------|
| `&` | ET | bit à 1 si les deux sont à 1 |
| `\|` | OU | bit à 1 si au moins un est à 1 |
| `^` | OU exclusif | bit à 1 si différents |
| `~` | NON | inverse les bits (`~x == -x - 1`) |
| `<<` | décalage gauche | multiplie par une puissance de 2 |
| `>>` | décalage droit | divise par une puissance de 2 |

Utilisations : masques, drapeaux, encodage bas niveau.

## 13. Précédence des opérateurs

Du plus prioritaire au moins prioritaire (extrait) :

1. `()` — parenthèses
2. `**` — puissance
3. `+x`, `-x`, `~x` — unaires
4. `*`, `/`, `//`, `%`
5. `+`, `-`
6. `<<`, `>>`
7. `&`
8. `^`
9. `|`
10. comparaisons (`==`, `<`, `in`, `is`, ...)
11. `not`
12. `and`
13. `or`
14. affectations (`=`, `+=`, `:=`, ...)

```python
# Exemple : Précédence des opérateurs.
print(2 + 3 * 4)
print((2 + 3) * 4)
print(not True == False)
```

**Sortie attendue**

```text
14
20
True
```

La dernière expression est interprétée comme `not (True == False)`, donc
`not False`, donc `True`.

En cas de doute, mettez des parenthèses : la lisibilité prime.

## 14. Surcharge d'opérateurs

Les opérateurs ne sont pas réservés aux nombres :

```python
print("a" + "b")       # concaténation
print([1] + [2])       # concaténation de listes
print("ab" * 2)        # répétition
print(2 in [1, 2, 3])  # appartenance
```

En POO, on peut redéfinir ces comportements via les méthodes magiques (chapitre
33).

## Points clés

- `and` et `or` renvoient un opérande et font du short-circuit.
- Les valeurs vides et nulles sont fausses ; `"0"` et `[0]` sont vrais.
- `==` compare les valeurs, `is` les identités.
- `in` teste les clés pour un dictionnaire.
- Les opérateurs binaires manipulent les bits.
- En cas de doute sur la précédence, utilisez des parenthèses.

## Exercices

1. Prédire puis vérifier `[] or [1]`, `[0] and "x"`, `not 0`.
2. Écrire une condition qui vérifie `0 < n < 100` en un seul test.
3. Afficher les bits de `10` et tester un masque.
4. Expliquer pourquoi `"0"` est vrai.
5. Utiliser `:=` pour lire une valeur et la tester dans la même expression.
