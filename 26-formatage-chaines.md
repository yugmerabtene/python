# Chapitre 26 — Formatage des chaînes

## Objectifs

- Maîtriser les f-strings et leur mini-langage de format.
- Aligner, remplir, signer et arrondir.
- Formater nombres, pourcentages et dates.
- Comparer f-strings, `format()` et `%`.

---

## 1. Les trois méthodes

```python
nom = "Alice"
age = 30

print(f"{nom} a {age} ans")          # f-string
print("{} a {} ans".format(nom, age))  # format()
print("%s a %d ans" % (nom, age))     # %
```

**Sortie attendue**

```text
Alice a 30 ans
Alice a 30 ans
Alice a 30 ans
```

Les f-strings (Python 3.6+) sont les plus lisibles et les plus rapides.
`format()` reste utile pour les modèles réutilisables. L'opérateur `%` est
historique.

## 2. Expressions dans les f-strings

```python
# Exemple : Expressions dans les f-strings.
prix = 1.5
quantite = 3
print(f"Total : {prix * quantite} €")
```

**Sortie attendue**

```text
Total : 4.5 €
```

On peut appeler des fonctions et accéder à des attributs :

```python
# Exemple : Expressions dans les f-strings.
nom = "alice"
print(f"{nom.upper()} a {len(nom)} lettres")
```

**Sortie attendue**

```text
ALICE a 5 lettres
```

## 3. Alignement et remplissage

Syntaxe : `{valeur:[remplissage][alignement][largeur]}`.

```python
# Exemple : Alignement et remplissage.
print(f"|{42:5}|")
print(f"|{42:<5}|")
print(f"|{42:^5}|")
print(f"|{42:>5}|")
print(f"|{'abc':*^9}|")
```

**Sortie attendue**

```text
|   42|
|42   |
| 42  |
|   42|
|***abc***|
```

| Alignement | Sens |
|------------|------|
| `<` | à gauche |
| `^` | centré |
| `>` | à droite |
| `=` | après le signe (nombres) |

## 4. Signe et zéros

```python
# Exemple : Signe et zéros.
print(f"{42:+d}")
print(f"{-42:+d}")
print(f"{42:08.2f}")
```

**Sortie attendue**

```text
+42
-42
00042.00
```

Le `0` devant la largeur remplit avec des zéros.

## 5. Nombres

```python
# Exemple : Nombres.
print(f"{3.14159:.2f}")
print(f"{1234567:,}")
print(f"{1234.5:.2e}")
print(f"{0.25:.1%}")
```

**Sortie attendue**

```text
3.14
1,234,567
1.23e+03
25.0%
```

| Type | Sens |
|------|------|
| `d` | entier |
| `f` | flottant |
| `e` | notation scientifique |
| `%` | pourcentage |
| `,` | séparateur de milliers |

## 6. Bases numériques

```python
print(f"{255:b}")
print(f"{255:o}")
print(f"{255:x}")
print(f"{255:#x}")
```

**Sortie attendue**

```text
11111111
377
ff
0xff
```

`#` ajoute le préfixe (`0b`, `0o`, `0x`).

## 7. Conversion `!r` et `!s`

```python
# Exemple : Conversion !r et !s.
nom = "Alice"
print(f"{nom!r}")
print(f"{nom!s}")
```

**Sortie attendue**

```text
'Alice'
Alice
```

`!r` utilise `repr()` ; `!s` utilise `str()`.

## 8. Mode débogage `=`

```python
# Exemple : Mode débogage =.
x = 10
nom = "Alice"
print(f"{x=}")
print(f"{nom=}")
```

**Sortie attendue**

```text
x=10
nom='Alice'
```

Très pratique pendant la mise au point.

## 9. Largeur dynamique

```python
# Exemple : Largeur dynamique.
for nom in ["a", "abc", "abcdef"]:
    print(f"{nom:>8}")
```

**Sortie attendue**

```text
       a
     abc
  abcdef
```

On peut passer la largeur en variable :

```python
# Exemple : Largeur dynamique.
largeur = 8
print(f"{'abc':>{largeur}}")
```

**Sortie attendue**

```text
     abc
```

## 10. Formatage de dates

```python
# Exemple : Formatage de dates.
from datetime import datetime

dt = datetime(2026, 1, 15, 10, 30)
print(f"{dt:%d/%m/%Y %H:%M}")
```

**Sortie attendue**

```text
15/01/2026 10:30
```

## 11. `format()` avec champs nommés

```python
# Exemple : format() avec champs nommés.
modele = "{nom} a {age} ans"
print(modele.format(nom="Alice", age=30))
print(modele.format_map({"nom": "Bob", "age": 25}))
```

**Sortie attendue**

```text
Alice a 30 ans
Bob a 25 ans
```

Un modèle peut être réutilisé sans répéter les f-strings.

## 12. Opérateur `%`

```python
# Exemple : Opérateur %.
print("%s a %d ans" % ("Alice", 30))
print("%.2f" % 3.14159)
print("%05d" % 42)
```

**Sortie attendue**

```text
Alice a 30 ans
3.14
00042
```

Ce style est déconseillé pour du code neuf, mais reste présent dans l'existant.

## 13. `string.Template`

Pour des modèles avec des substitutions simples et sûres :

```python
# Exemple : string.Template.
from string import Template

t = Template("$nom a $age ans")
print(t.substitute(nom="Alice", age=30))
```

**Sortie attendue**

```text
Alice a 30 ans
```

`Template` évite d'interpréter des accolades, utile pour des textes externes.

## 14. Pièges

1. Oublier le `f` devant la chaîne : `"{x}"` reste littéral.
2. Les accolades littérales doivent être doublées : `f"{{x}}"` affiche `{x}`.
3. Un format incompatible lève `ValueError`.
4. `%` avec un seul argument n'a pas besoin de tuple.
5. Les séparateurs de milliers dépendent du format, pas de la locale, avec `,`.

## 15. Mise en pratique

Afficher un ticket de caisse aligné :

```python
produits = [("Café", 1.50), ("Snack", 2.00), ("Eau", 0.80)]
for nom, prix in produits:
    # Nom aligné à gauche sur 10 caractères, prix à droite sur 6.
    print(f"{nom:<10}{prix:>6.2f} €")
```

**Sortie attendue**

```text
Café        1.50 €
Snack       2.00 €
Eau         0.80 €
```

## Points clés

- Les f-strings sont la méthode recommandée.
- Le format `{valeur:spec}` contrôle alignement, largeur, signe et précision.
- `,` sépare les milliers, `%` affiche un pourcentage.
- `!r` et `!s` choisissent `repr` ou `str`.
- `x=` affiche le nom et la valeur.
- Les dates se formatent directement dans une f-string.

## Exercices

1. Afficher un tableau de prix aligné à droite.
2. Formater un pourcentage avec une décimale.
3. Afficher un entier en binaire, octal et hexadécimal.
4. Utiliser `!r` pour afficher une chaîne entre guillemets.
5. Formater une date au format `JJ/MM/AAAA`.
