# Chapitre 04 — Variables

## Objectifs

- Comprendre qu'une variable Python est une référence, pas une boîte.
- Distinguer typage dynamique, mutabilité et identité.
- Maîtriser les affectations multiples et le déballage.
- Connaître les règles de nommage et les portées de base.

---

## 1. Créer une variable

Une variable est créée par une affectation. Aucune déclaration préalable n'est
nécessaire :

```python
# Exemple : Créer une variable.
age = 30
nom = "Alice"
print(age, nom)
```

**Sortie attendue**

```text
30 Alice
```

Une variable est un **nom qui référence un objet**. L'objet vit dans la mémoire ;
le nom pointe vers lui.

```python
x = 10
print(id(x))     # identifiant de l'objet référencé
```

`id()` renvoie un entier qui identifie l'objet pendant sa durée de vie. Deux
noms peuvent référencer le même objet.

## 2. Typage dynamique

Le type appartient à la valeur, pas au nom :

```python
x = 42
print(type(x))   # <class 'int'>

x = "bonjour"
print(type(x))   # <class 'str'>
```

**Sortie attendue**

```text
<class 'int'>
<class 'str'>
```

C'est autorisé. Cela ne signifie pas que Python est faiblement typé : les
opérations invalides échouent.

## 3. Références et mutabilité

Cette distinction explique la plupart des erreurs de débutant.

```python
a = [1, 2, 3]
b = a            # b référence le même objet que a
b.append(4)

print(a)         # [1, 2, 3, 4]
print(a is b)    # True
```

**Sortie attendue**

```text
[1, 2, 3, 4]
True
```

Pour copier une liste, il faut le demander explicitement :

```python
a = [1, 2, 3]
b = a.copy()     # copie superficielle
b.append(4)

print(a)         # [1, 2, 3]
print(b)         # [1, 2, 3, 4]
```

Les objets **immuables** (`int`, `str`, `tuple`, `frozenset`) ne peuvent pas être
modifiés sur place. Une opération crée un nouvel objet :

```python
s = "abc"
t = s.upper()
print(s)   # abc
print(t)   # ABC
```

## 4. `==` et `is`

- `==` compare les **valeurs**.
- `is` compare les **identités** (même objet en mémoire).

```python
a = [1, 2]
b = [1, 2]
print(a == b)   # True
print(a is b)   # False
```

**Sortie attendue**

```text
True
False
```

`is` ne doit pas servir à comparer des valeurs. Il sert notamment à comparer
`None` : `x is None`.

## 5. Affectation multiple

Plusieurs variables en une ligne :

```python
# Exemple : Affectation multiple.
x, y, z = "Orange", "Banane", "Cerise"
print(x, y, z)
```

**Sortie attendue**

```text
Orange Banane Cerise
```

Même valeur pour plusieurs variables :

```python
# Exemple : Affectation multiple.
a = b = c = 0
print(a, b, c)
```

**Sortie attendue**

```text
0 0 0
```

## 6. Déballage (unpacking)

Déballer une séquence :

```python
# Exemple : Déballage (unpacking).
fruits = ["pomme", "banane", "cerise"]
x, y, z = fruits
print(x)
```

**Sortie attendue**

```text
pomme
```

Le nombre d'éléments doit correspondre, sinon `ValueError`. L'étoile permet de
récupérer le reste :

```python
premier, *reste = [1, 2, 3, 4]
print(premier)   # 1
print(reste)     # [2, 3, 4]
```

Échanger deux variables sans variable temporaire :

```python
# Exemple : Déballage (unpacking).
a, b = 1, 2
a, b = b, a
print(a, b)
```

**Sortie attendue**

```text
2 1
```

## 7. Noms de variables

Règles obligatoires :

- commencer par une lettre ou `_` ;
- ne contenir que lettres, chiffres et `_` ;
- ne pas commencer par un chiffre ;
- ne pas être un mot-clé réservé (`if`, `class`, `for`, `None`, `True`, etc.) ;
- être sensible à la casse (`age`, `Age` et `AGE` sont différents).

Valides :

```python
# Exemple : Noms de variables.
age = 1
_age = 2
nom_complet = "Alice"
prix2 = 3.5
```

Invalides :

```python
2age = 1       # commence par un chiffre
nom-complet = "x"  # tiret interprété comme soustraction
class = "x"    # mot-clé réservé
```

Convention PEP 8 :

| Usage | Style | Exemple |
|-------|-------|---------|
| Variable / fonction | `snake_case` | `nom_complet` |
| Constante | `MAJUSCULES` | `TAUX_TVA` |
| Classe | `PascalCase` | `CompteBancaire` |
| « Privé » | préfixe `_` | `_cache` |

## 8. Constantes

Python n'a pas de constante imposée par le langage. La convention est d'écrire
le nom en majuscules :

```python
# Exemple : Constantes.
TAUX_TVA = 0.20
```

Rien n'empêche techniquement de la modifier, mais l'outil et le lecteur
comprennent l'intention.

## 9. Variables globales et locales

Une variable créée hors fonction est globale. Une variable créée dans une
fonction est locale.

```python
compteur = 0


def incrementer():
    compteur = 1     # variable locale, différente de la globale
    print("local :", compteur)


incrementer()
print("global :", compteur)
```

**Sortie attendue**

```text
local : 1
global : 0
```

Pour modifier la globale, il faut le déclarer :

```python
# Exemple : Variables globales et locales.
compteur = 0


def incrementer():
    global compteur
    compteur += 1


incrementer()
print(compteur)
```

**Sortie attendue**

```text
1
```

L'usage de `global` est à limiter : préférez passer des arguments et retourner
des valeurs.

`nonlocal` concerne une variable d'une fonction englobante (voir chapitre 16) :

```python
# Exemple : Variables globales et locales.
def externe():
    valeur = 0

    def interne():
        nonlocal valeur
        valeur += 1
        return valeur

    return interne()
```

## 10. Supprimer une variable

```python
# Exemple : Supprimer une variable.
x = 10
del x
print(x)
```

```text
NameError: name 'x' is not defined
```

`del` supprime la **liaison** entre le nom et l'objet. L'objet est libéré plus
tard si plus aucun nom ne le référence.

## 11. Afficher des variables

```python
# Exemple : Afficher des variables.
x = 5
y = "Jean"
print(x, y)
```

**Sortie attendue**

```text
5 Jean
```

Avec concaténation, il faut convertir :

```python
# Exemple : Afficher des variables.
print("x vaut " + str(x))
```

**Sortie attendue**

```text
x vaut 5
```

Les f-strings restent la méthode la plus lisible :

```python
# Exemple : Afficher des variables.
print(f"x vaut {x} et y vaut {y}")
```

**Sortie attendue**

```text
x vaut 5 et y vaut Jean
```

## Projet — le distributeur

Les prix et le crédit se stockent en centimes, dans des variables entières.

```python
# Prix du café en centimes.
PRIX_CAFE = 150
# Nombre de cafés disponibles au départ.
STOCK_CAFE = 5
# Crédit inséré par l'utilisateur, en centimes.
credit = 0

# On insère 2 € (200 centimes).
credit += 200
# Le crédit suffit-il pour acheter un café ?
print(credit >= PRIX_CAFE)
```

**Sortie attendue**

```text
True
```

Une constante écrite en majuscules ne change pas pendant l'exécution. Le crédit,
lui, varie au fil des pièces insérées.

## Points clés

- Une variable est un nom qui référence un objet.
- Le type est porté par la valeur ; il peut changer.
- Les objets mutables partagés peuvent surprendre : copiez explicitement.
- `==` compare les valeurs ; `is` compare les identités.
- Le déballage avec `*` récupère le reste d'une séquence.
- Respectez `snake_case` et les majuscules pour les constantes.
- `global` et `nonlocal` modifient une portée extérieure, à utiliser avec
  parcimonie.

## Exercices

1. Créer deux variables qui référencent la même liste, modifier l'une, observer
   l'autre.
2. Échanger trois variables avec un déballage.
3. Écrire une fonction qui incrémente une variable globale, puis une version
   sans `global`.
4. Afficher le type et l'`id()` de plusieurs objets.
