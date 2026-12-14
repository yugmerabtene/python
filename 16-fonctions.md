# Chapitre 16 — Fonctions

## Objectifs

- Définir et appeler des fonctions.
- Maîtriser paramètres positionnels, nommés, par défaut et variables.
- Comprendre `*args`, `**kwargs`, `*` et `/`.
- Connaître les portées, les decorators, les lambdas, la récursion et les
  generators.

---

## 1. Définir une fonction

```python
# Exemple : Définir une fonction.
def saluer(nom):
    return f"Bonjour {nom}"


print(saluer("Alice"))
```

**Sortie attendue**

```text
Bonjour Alice
```

Une fonction sans `return` renvoie `None` :

```python
# Exemple : Définir une fonction.
def rien():
    pass


print(rien())
```

**Sortie attendue**

```text
None
```

## 2. Paramètres et arguments

```python
# Exemple : Paramètres et arguments.
def soustraire(a, b):
    return a - b


print(soustraire(10, 3))
print(soustraire(b=3, a=10))
```

**Sortie attendue**

```text
7
7
```

- Positionnel : l'ordre compte.
- Nommé : le nom compte, pas l'ordre.

Mélange : les positionnels d'abord, les nommés ensuite.

```python
# Exemple : Paramètres et arguments.
print(soustraire(10, b=3))
```

## 3. Valeurs par défaut

```python
# Exemple : Valeurs par défaut.
def puissance(base, exposant=2):
    return base ** exposant


print(puissance(3))
print(puissance(3, 4))
```

**Sortie attendue**

```text
9
81
```

Parmi les paramètres positionnels, ceux avec défaut suivent ceux sans défaut.
Après `*`, les paramètres keyword-only peuvent avoir un défaut dans n'importe
quel ordre.

### Piège des défauts mutables

```python
# Exemple : Piège des défauts mutables.
def ajouter(x, liste=[]):
    liste.append(x)
    return liste


print(ajouter(1))
print(ajouter(2))
```

**Sortie attendue**

```text
[1]
[1, 2]
```

La liste par défaut est créée **une seule fois** et partagée entre les appels.
Correction :

```python
# Exemple : Piège des défauts mutables.
def ajouter(x, liste=None):
    if liste is None:
        liste = []
    liste.append(x)
    return liste


print(ajouter(1))
print(ajouter(2))
```

**Sortie attendue**

```text
[1]
[2]
```

## 4. `*args` : arguments positionnels variables

```python
# Exemple : *args : arguments positionnels variables.
def somme(*args):
    print(args)
    return sum(args)


print(somme(1, 2, 3))
```

**Sortie attendue**

```text
(1, 2, 3)
6
```

`args` est un **tuple**.

## 5. `**kwargs` : arguments nommés variables

```python
# Exemple : **kwargs : arguments nommés variables.
def afficher(**kwargs):
    print(kwargs)
    for cle, valeur in kwargs.items():
        print(cle, valeur)


afficher(nom="Alice", age=30)
```

**Sortie attendue**

```text
{'nom': 'Alice', 'age': 30}
nom Alice
age 30
```

`kwargs` est un **dictionnaire**.

## 6. Combiner les paramètres

Ordre recommandé :

```python
# Exemple : Combiner les paramètres.
def f(a, b=0, *args, c, d=0, **kwargs):
    return a, b, args, c, d, kwargs


print(f(1, 2, 3, 4, c=5, e=6))
```

**Sortie attendue**

```text
(1, 2, (3, 4), 5, 0, {'e': 6})
```

- `a`, `b` : positionnels.
- `*args` : positionnels supplémentaires.
- `c` : nommé obligatoire (après `*args` ou `*`).
- `d` : nommé avec défaut.
- `**kwargs` : nommés supplémentaires.

## 7. Paramètres nommés obligatoires (`*`)

```python
# Exemple : Paramètres nommés obligatoires (*).
def creer(*, nom, age):
    return nom, age


print(creer(nom="Alice", age=30))
creer("Alice", 30)
```

**Sortie attendue**

```text
('Alice', 30)
```

puis

```text
TypeError: creer() takes 0 positional arguments but 2 were given
```

## 8. Paramètres positionnels uniquement (`/`)

```python
def diviser(a, /, b):
    return a / b


print(diviser(10, 2))
# diviser(a=10, b=2)  # TypeError
```

`/` (Python 3.8+) interdit de passer `a` par nom. Peu utilisé, mais présent
dans la bibliothèque standard.

## 9. Valeur de retour

Une fonction peut renvoyer plusieurs valeurs via un tuple :

```python
# Exemple : Valeur de retour.
def stats(valeurs):
    return min(valeurs), max(valeurs)


petit, grand = stats([3, 1, 8])
print(petit, grand)
```

**Sortie attendue**

```text
1 8
```

`return` interrompt immédiatement la fonction.

## 10. Portée des variables (LEGB)

Python recherche un nom selon l'ordre :

1. **L**ocal (fonction courante)
2. **E**nclosing (fonction englobante)
3. **G**lobal (module)
4. **B**uilt-in (fonctions intégrées)

```python
# Exemple : Portée des variables (LEGB).
x = "global"


def externe():
    x = "englobant"

    def interne():
        x = "local"
        print(x)

    interne()


externe()
```

**Sortie attendue**

```text
local
```

## 11. `global` et `nonlocal`

```python
# Exemple : global et nonlocal.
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

`global` vise le module. `nonlocal` vise la fonction englobante :

```python
# Exemple : global et nonlocal.
def fabriquer_compteur():
    n = 0

    def incrementer():
        nonlocal n
        n += 1
        return n

    return incrementer


c = fabriquer_compteur()
print(c())
print(c())
```

**Sortie attendue**

```text
1
2
```

## 12. Affectation locale et `UnboundLocalError`

```python
# Exemple : Affectation locale et UnboundLocalError.
x = 1


def f():
    print(x)
    x = 2


f()
```

```text
UnboundLocalError: cannot access local variable 'x' where it is not associated with a value
```

Le libellé exact dépend de la version de Python (message ci-dessus en 3.11+).

Parce que `x` est affecté dans la fonction, Python le considère local dans toute
la fonction. Utilisez `global` ou renommez.

## 13. Fonctions anonymes (`lambda`)

```python
# Exemple : Fonctions anonymes (lambda).
carre = lambda x: x * x
print(carre(5))

print((lambda a, b: a + b)(2, 3))
```

**Sortie attendue**

```text
25
5
```

Une lambda est une fonction à une seule expression. Elle est utile comme
argument :

```python
# Exemple : Fonctions anonymes (lambda).
mots = ["banane", "kiwi", "ananas"]
print(sorted(mots, key=lambda m: len(m)))
```

**Sortie attendue**

```text
['kiwi', 'banane', 'ananas']
```

## 14. `map`, `filter`, `sum`

```python
# Exemple : map, filter, sum.
nombres = [1, 2, 3, 4]

print(list(map(lambda x: x * 2, nombres)))
print(list(filter(lambda x: x % 2 == 0, nombres)))
print(sum(nombres))
```

**Sortie attendue**

```text
[2, 4, 6, 8]
[2, 4]
10
```

Une list comprehension est souvent plus lisible :

```python
# Exemple : map, filter, sum.
print([x * 2 for x in nombres])
print([x for x in nombres if x % 2 == 0])
```

## 15. Decorators

Un decorator est une fonction qui prend une fonction et renvoie une fonction
enveloppée.

```python
# Exemple : Decorators.
def logue(fonction):
    def enveloppe(*args, **kwargs):
        print(f"appel de {fonction.__name__}")
        return fonction(*args, **kwargs)

    return enveloppe


@logue
def addition(a, b):
    return a + b


print(addition(2, 3))
```

**Sortie attendue**

```text
appel de addition
5
```

`@logue` équivaut à `addition = logue(addition)`.

Les decorators servent à la journalisation, au chronométrage, à la mise en
cache, aux contrôles d'accès, etc.

## 16. Récursion

Une fonction récursive s'appelle elle-même.

```python
# Exemple : Récursion.
def factorielle(n):
    if n <= 1:
        return 1
    return n * factorielle(n - 1)


print(factorielle(5))
```

**Sortie attendue**

```text
120
```

Chaque appel consomme une frame. Python limite la profondeur (environ 1000 par
défaut). Pour des calculs profonds, préférez une boucle.

## 17. Generators

Un generator produit des valeurs à la demande avec `yield`.

```python
# Exemple : Generators.
def compte(maximum):
    n = 1
    while n <= maximum:
        yield n
        n += 1


print(list(compte(3)))

for n in compte(3):
    print(n)
```

**Sortie attendue**

```text
[1, 2, 3]
1
2
3
```

Un generator utilise lazy evaluation : il ne calcule qu'à l'itération. Il est épuisé
après usage.

```python
# Exemple : Generators.
g = compte(2)
print(list(g))
print(list(g))
```

**Sortie attendue**

```text
[1, 2]
[]
```

## 18. Docstrings et annotations

```python
# Exemple : Docstrings et annotations.
def aire(largeur: float, hauteur: float) -> float:
    """Renvoie l'aire d'un rectangle."""
    return largeur * hauteur


print(aire(2, 3))
print(aire.__doc__)
```

**Sortie attendue**

```text
6
Renvoie l'aire d'un rectangle.
```

Les annotations ne sont pas vérifiées à l'exécution ; elles documentent et
alimentent les outils (IDE, mypy).

## 19. Les fonctions sont des objets

```python
# Exemple : Les fonctions sont des objets.
def saluer():
    return "salut"


f = saluer
print(f())
print(callable(f))
```

**Sortie attendue**

```text
salut
True
```

On peut les passer en argument, les stocker dans des listes, les renvoyer.

## 20. Pièges

1. Défaut mutable partagé : utilisez `None`.
2. `print` au lieu de `return`.
3. Oublier `global` / `nonlocal`.
4. Confondre `*args` (tuple) et `**kwargs` (dict).
5. Ordre invalide des paramètres.
6. Récursion sans condition d'arrêt : `RecursionError`.
7. Generator déjà épuisé.

## Projet — le distributeur

Le calcul du rendu est isolé dans une fonction testable.

```python
def formater_prix(centimes):
    # Convertit des centimes en euros avec deux décimales.
    return f"{centimes / 100:.2f} €"


# 150 centimes = 1,50 €
print(formater_prix(150))
```

**Sortie attendue**

```text
1.50 €
```

La fonction `calculer_rendu(montant, stock)` renvoie un dictionnaire de pièces ou
`None`. Comme elle ne lit pas le clavier et n'écrit pas de fichier, on peut la
tester directement.

## Points clés

- `return` renvoie une valeur ; sans lui, la fonction renvoie `None`.
- Les paramètres par défaut sont évalués une seule fois.
- `*args` est un tuple, `**kwargs` un dictionnaire.
- `*` force des arguments nommés, `/` force des positionnels.
- La portée suit LEGB.
- Un decorator enveloppe une fonction.
- Un generator produit des valeurs à la demande (lazy evaluation) avec `yield`.

## Exercices

1. Écrire `moyenne(*nombres)` qui renvoie `None` si aucun nombre.
2. Écrire une fonction avec un paramètre nommé obligatoire.
3. Créer un decorator qui mesure le temps d'exécution.
4. Écrire une fonction récursive qui calcule la somme d'une liste.
5. Créer un generator de nombres pairs.
6. Corriger une fonction qui utilise une liste par défaut.
