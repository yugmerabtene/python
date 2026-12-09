# Chapitre 13 — Conditions `if` / `else`

## Objectifs

- Écrire des conditions lisibles et correctes.
- Utiliser `if`, `elif`, `else`, les conditions imbriquées et `pass`.
- Comprendre la véracité et l'opérateur ternaire.
- Éviter les pièges classiques.

---

## 1. `if` simple

```python
# Exemple : if simple.
age = 18

if age >= 18:
    print("majeur")
```

**Sortie attendue**

```text
majeur
```

La condition est une expression évaluée en booléen. L'indentation définit le
bloc.

## 2. `if` / `else`

```python
# Exemple : if / else.
age = 16

if age >= 18:
    print("majeur")
else:
    print("mineur")
```

**Sortie attendue**

```text
mineur
```

## 3. `if` / `elif` / `else`

```python
# Exemple : if / elif / else.
note = 14

if note >= 16:
    print("très bien")
elif note >= 14:
    print("bien")
elif note >= 10:
    print("passable")
else:
    print("insuffisant")
```

**Sortie attendue**

```text
bien
```

Les conditions sont testées dans l'ordre. Dès qu'une est vraie, les suivantes
sont ignorées.

## 4. Conditions combinées

```python
# Exemple : Conditions combinées.
age = 25
permis = True

if age >= 18 and permis:
    print("peut conduire")
```

**Sortie attendue**

```text
peut conduire
```

`and`, `or` et `not` se combinent. Utilisez des parenthèses si la logique est
ambiguë :

```python
# Exemple : Conditions combinées.
if (age >= 18 and permis) or est_urgence:
    ...
```

## 5. Véracité

Une condition n'a pas besoin d'être un booléen strict :

```python
# Exemple : Véracité.
nom = "Alice"
if nom:
    print("nom fourni")

liste = []
if not liste:
    print("liste vide")
```

**Sortie attendue**

```text
nom fourni
liste vide
```

Rappel : `None`, `False`, les zéros numériques (`0`, `0.0`, `0j`) et les
conteneurs vides (`""`, `()`, `[]`, `{}`, `set()`) sont faux ; tout le reste est
vrai. Un objet personnalisé peut définir `__bool__` ou `__len__`.

## 6. Conditions imbriquées

```python
# Exemple : Conditions imbriquées.
age = 20
membre = False

if age >= 18:
    if membre:
        print("accès complet")
    else:
        print("accès limité")
```

**Sortie attendue**

```text
accès limité
```

On peut souvent aplatir avec `and` :

```python
# Exemple : Conditions imbriquées.
if age >= 18 and membre:
    print("accès complet")
elif age >= 18:
    print("accès limité")
```

Trop d'imbrication nuit à la lisibilité. Préférez les retours précoces dans les
fonctions.

## 7. Forme abrégée (ternaire)

```python
# Exemple : Forme abrégée (ternaire).
age = 20
statut = "majeur" if age >= 18 else "mineur"
print(statut)
```

**Sortie attendue**

```text
majeur
```

Forme générale : `valeur_si_vrai if condition else valeur_si_faux`. À réserver
aux expressions simples.

## 8. `pass`

`pass` ne fait rien. Il sert à écrire un bloc syntaxiquement valide :

```python
x = 10

if x > 0:
    pass  # à compléter plus tard
```

Sans `pass`, un bloc vide lève `IndentationError`.

## 9. Pièges classiques

### Confondre `=` et `==`

```python
# Exemple : Confondre = et ==.
x = 5
if x = 5:
    print("égal")
```

```text
SyntaxError: invalid syntax. Maybe you meant '==' or ':=' instead of '='?
```

`=` affecte ; `==` compare. Le libellé exact peut varier selon la version.

### Condition toujours vraie

```python
# Exemple : Condition toujours vraie.
x = 5
if x > 1 or x < 10:
    print("toujours vrai")
```

**Sortie attendue**

```text
toujours vrai
```

Il fallait probablement `and`.

### `elif` après `else`

`else` doit être le dernier. Un `elif` après `else` est une erreur de syntaxe.

### Chaîne non vide

```python
# Exemple : Chaîne non vide.
reponse = "non"
if reponse:
    print("vrai")
```

**Sortie attendue**

```text
vrai
```

Toute chaîne non vide est vraie, y compris `"non"` et `"False"`. Pour tester une
réponse, comparez explicitement :

```python
# Exemple : Chaîne non vide.
if reponse == "oui":
    ...
```

### Comparaison chaînée

```python
# Exemple : Comparaison chaînée.
x = 5
if 0 < x < 10:
    print("dans l'intervalle")
```

**Sortie attendue**

```text
dans l'intervalle
```

C'est l'équivalent de `0 < x and x < 10`.

## 10. Retours précoces

Dans une fonction, sortir tôt simplifie les conditions :

```python
# Exemple : Retours précoces.
def categorie(age):
    if age < 0:
        return "invalide"
    if age < 12:
        return "enfant"
    if age < 18:
        return "adolescent"
    return "adulte"


print(categorie(15))
```

**Sortie attendue**

```text
adolescent
```

## Points clés

- Les blocs sont définis par l'indentation.
- Les conditions sont testées dans l'ordre ; `elif` évite les tests inutiles.
- Une valeur vide ou nulle est fausse.
- `=` affecte, `==` compare.
- `pass` remplit un bloc vide.
- Préférez les retours précoces aux imbrications profondes.

## Exercices

1. Classer un nombre en négatif, nul ou positif.
2. Vérifier qu'une année est bissextile.
3. Afficher la mention correspondant à une note.
4. Réécrire une condition imbriquée avec `and` / `elif`.
5. Provoquer puis corriger une erreur `=` au lieu de `==`.
