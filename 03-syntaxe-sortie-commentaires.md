# Chapitre 03 — Syntaxe, sortie et commentaires

## Objectifs

- Comprendre les instructions, les blocs et l'indentation.
- Maîtriser les continuations de ligne et le point-virgule.
- Connaître la signature complète de `print()`.
- Distinguer commentaires, docstrings et chaînes de caractères.

---

## 1. Instructions et expressions

Une **instruction** est une action exécutée par l'interpréteur. Une
**expression** est un morceau de code qui produit une valeur.

```python
x = 3 + 4      # instruction d'affectation contenant l'expression 3 + 4
print(x)       # instruction d'appel de fonction
```

Python exécute les instructions de haut en bas, sauf indication contraire
(conditions, boucles, fonctions).

## 2. Fin d'instruction

En Python, une instruction se termine à la fin de la ligne. Le point-virgule est
autorisé mais rarement utilisé :

```python
a = 1
b = 2
print(a + b)   # 3
```

Version avec point-virgule, déconseillée hors cas particuliers :

```python
a = 1; b = 2; print(a + b)  # 3
```

Deux instructions sur la même ligne sans séparateur produisent une
`SyntaxError`.

## 3. Indentation significative

Python délimite les blocs par l'indentation, pas par des accolades. Quatre
espaces par niveau sont la convention (PEP 8).

```python
# Exemple : Indentation significative.
if True:
    print("dans le bloc")
print("hors du bloc")
```

**Sortie attendue**

```text
dans le bloc
hors du bloc
```

Règles :

- L'indentation doit être cohérente dans un même bloc.
- Mélanger tabulations et espaces peut provoquer `TabError` ou
  `IndentationError`.
- Configurer l'éditeur pour insérer des espaces plutôt que des tabulations.

Exemple d'erreur volontaire :

```python
# Exemple : Indentation significative.
if True:
print("erreur")
```

```text
IndentationError: expected an indented block after 'if' statement on line 2
```

## 4. Continuation de ligne

Une instruction trop longue peut être découpée de deux façons.

### Continuation explicite avec `\`

```python
total = 1 + 2 + \
        3 + 4
print(total)  # 10
```

### Continuation implicite entre parenthèses, crochets ou accolades

C'est la méthode recommandée :

```python
total = (
    1 + 2
    + 3 + 4
)
print(total)  # 10
```

À l'intérieur de `()`, `[]` ou `{}`, Python ignore les retours à la ligne.

## 5. La fonction `print()`

Signature simplifiée :

```python
# print(*objects, sep=" ", end="\n", file=None, flush=False)
```

- `*objects` : un ou plusieurs objets à afficher.
- `sep` : séparateur entre les objets (espace par défaut).
- `end` : caractère de fin (retour à la ligne par défaut).
- `file` : flux de sortie (`sys.stdout` par défaut).
- `flush` : force l'écriture immédiate.

```python
# Exemple : La fonction print().
print("a", "b", "c")
print("a", "b", "c", sep="-")
print("sans retour", end="")
print(" à la ligne")
```

**Sortie attendue**

```text
a b c
a-b-c
sans retour à la ligne
```

`print()` renvoie toujours `None` :

```python
# Exemple : La fonction print().
resultat = print("x")
print(resultat)
```

**Sortie attendue**

```text
x
None
```

## 6. Afficher des nombres et des calculs

```python
# Exemple : Afficher des nombres et des calculs.
print(3 + 3)
print(2 * 5)
print("J'ai", 35, "ans")
print(0.1 + 0.2)
```

**Sortie attendue**

```text
6
10
J'ai 35 ans
0.30000000000000004
```

La dernière ligne illustre la représentation binaire des flottants. Le
comportement est normal et sera détaillé au chapitre 06.

## 7. Mélanger types et chaînes

Avec `print()` et une virgule, les types sont convertis automatiquement en
chaînes :

```python
# Exemple : Mélanger types et chaînes.
age = 20
print("Âge :", age)
```

**Sortie attendue**

```text
Âge : 20
```

Avec l'opérateur `+`, la conversion n'est pas automatique :

```python
# Exemple : Mélanger types et chaînes.
print("Âge : " + age)
```

```text
TypeError: can only concatenate str (not "int") to str
```

## 8. Les commentaires

Un commentaire commence par `#` et va jusqu'à la fin de la ligne :

```python
# commentaire sur toute la ligne
x = 10  # commentaire en fin de ligne
```

Les commentaires ne sont pas exécutés. Ils servent à expliquer le **pourquoi**,
pas à répéter le code.

Bon commentaire :

```python
# On arrondit au centime, car le prix est affiché en euros.
prix = round(total, 2)
```

Commentaire inutile :

```python
x = x + 1  # ajoute 1 à x
```

## 9. Docstrings

Une chaîne placée immédiatement après une définition de fonction, classe ou
module est une **docstring**, pas un commentaire :

```python
# Exemple : Docstrings.
def aire(largeur, hauteur):
    """Renvoie l'aire d'un rectangle."""
    return largeur * hauteur


print(aire.__doc__)
```

**Sortie attendue**

```text
Renvoie l'aire d'un rectangle.
```

Contrairement à un commentaire, une docstring est conservée à l'exécution et
accessible via `__doc__`. Elle est utilisée par `help()`.

## 10. Chaînes multilignes

Une chaîne entre triples guillemets peut couvrir plusieurs lignes :

```python
# Exemple : Chaînes multilignes.
texte = """Première ligne
Deuxième ligne"""
print(texte)
```

**Sortie attendue**

```text
Première ligne
Deuxième ligne
```

Une chaîne multiligne non affectée est souvent utilisée comme faux commentaire.
Préférez `#` pour commenter, et réservez les triples guillemets aux docstrings
ou aux vrais textes multilignes.

## 11. Encodage du fichier source

Python 3 lit les fichiers en UTF-8 par défaut. On peut le déclarer
explicitement :

```python
# -*- coding: utf-8 -*-
```

Cette ligne n'est plus nécessaire dans la majorité des cas, mais reste valable
si un outil ancien l'exige.

## Points clés

- Une instruction se termine à la fin de la ligne.
- L'indentation définit les blocs ; elle doit être cohérente.
- Les parenthèses permettent de continuer une ligne proprement.
- `print()` accepte `sep`, `end`, `file` et `flush`, et renvoie `None`.
- `#` commente ; les docstrings documentent et sont conservées.
- Ne mélangez pas tabulations et espaces.

## Exercices

1. Afficher `a-b-c` avec `print()` et `sep`.
2. Afficher deux valeurs sur la même ligne avec `end`.
3. Écrire une fonction avec une docstring, puis afficher `__doc__`.
4. Provoquer une `IndentationError`, puis la corriger.
