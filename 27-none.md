# Chapitre 27 — `None`

## Objectifs

- Comprendre la valeur `None` et son type.
- L'utiliser comme valeur par défaut et comme sentinelle.
- Éviter les comparaisons incorrectes.

---

## 1. Une valeur unique

`None` représente l'absence de valeur. Il n'existe qu'un seul objet `None`.

```python
# Exemple : Une valeur unique.
x = None
print(x)
print(type(x))
print(x is None)
print(bool(None))
```

**Sortie attendue**

```text
None
<class 'NoneType'>
True
False
```

`None` est **falsy** : il vaut `False` dans un contexte booléen.

## 2. Fonctions sans `return`

Une fonction sans `return` renvoie `None`.

```python
# Exemple : Fonctions sans return.
def saluer():
    print("bonjour")


resultat = saluer()
print(resultat)
```

**Sortie attendue**

```text
bonjour
None
```

Les méthodes qui modifient sur place renvoient souvent `None` :

```python
# Exemple : Fonctions sans return.
nombres = [3, 1, 2]
resultat = nombres.sort()
print(resultat)
print(nombres)
```

**Sortie attendue**

```text
None
[1, 2, 3]
```

## 3. `is None`, pas `== None`

```python
# Exemple : is None, pas == None.
x = None
print(x is None)
print(x == None)
```

**Sortie attendue**

```text
True
True
```

Les deux fonctionnent ici, mais `is None` est la convention. Il teste l'identité,
ce qui est correct pour un singleton, et ne dépend pas d'une éventuelle méthode
`__eq__` personnalisée.

## 4. `None` n'est pas `False`

```python
# Exemple : None n'est pas False.
print(None == False)
print(None == 0)
print(None == "")
print(bool(None))
```

**Sortie attendue**

```text
False
False
False
False
```

`None`, `False`, `0`, `""` et `[]` sont tous falsy, mais ils sont différents.

## 5. Valeur par défaut

```python
# Exemple : Valeur par défaut.
def afficher(message=None):
    if message is None:
        message = "aucun message"
    print(message)


afficher()
afficher("bonjour")
```

**Sortie attendue**

```text
aucun message
bonjour
```

N'utilisez pas un type mutable comme valeur par défaut (`def f(x=[])`) : la liste
serait partagée entre les appels. Utilisez `None` :

```python
# Exemple : Valeur par défaut.
def ajouter(element, liste=None):
    if liste is None:
        liste = []
    liste.append(element)
    return liste
```

## 6. Attribut optionnel

```python
# Exemple : Attribut optionnel.
class Client:
    def __init__(self, nom, email=None):
        self.nom = nom
        self.email = email


c = Client("Alice")
print(c.email)
print(c.email is None)
```

**Sortie attendue**

```text
None
True
```

## 7. Sentinelle

`None` sert parfois de marqueur « pas encore défini » :

```python
# Exemple : Sentinelle.
def chercher(valeurs, cible):
    for i, v in enumerate(valeurs):
        if v == cible:
            return i
    return None


print(chercher([10, 20, 30], 20))
print(chercher([10, 20, 30], 99))
```

**Sortie attendue**

```text
1
None
```

Si `None` est une valeur valide possible, utilisez une sentinelle dédiée :

```python
# Exemple : Sentinelle.
ABSENT = object()

def chercher(valeurs, cible):
    for i, v in enumerate(valeurs):
        if v == cible:
            return i
    return ABSENT
```

## 8. Pièges

1. Faire une opération avec `None` :

```python
# Exemple : Pièges.
None + 1
```

```text
TypeError: unsupported operand type(s) for +: 'NoneType' and 'int'
```

2. Confondre absence et valeur vide :

```python
# Exemple : Pièges.
d = {"email": None}
print("email" in d)
print(d.get("email"))
print(d.get("telephone"))
```

**Sortie attendue**

```text
True
None
None
```

`d.get("email")` et `d.get("telephone")` renvoient tous deux `None`, alors que
seule la clé `email` existe. Utilisez `"cle" in d` pour distinguer.

3. Utiliser `if x == None:` au lieu de `if x is None:`.

4. Retourner `None` implicitement alors qu'une valeur était attendue.

## 9. Typage optionnel

Avec les annotations :

```python
# Exemple : Typage optionnel.
def trouver(nom: str) -> str | None:
    if nom == "Alice":
        return "trouvé"
    return None
```

`str | None` indique clairement qu'un résultat peut être absent.

## 10. Mise en pratique

```python
produits = {"Café": 1.50, "Snack": 2.00}

# get renvoie None si la clé est absente.
prix = produits.get("Thé")
if prix is None:
    print("produit inconnu")
else:
    print(prix)
```

**Sortie attendue**

```text
produit inconnu
```

## Points clés

- `None` représente l'absence de valeur ; son type est `NoneType`.
- Une fonction sans `return` renvoie `None`.
- Comparez avec `is None`.
- `None` est falsy mais différent de `False` et `0`.
- Utilisez `None` comme valeur par défaut non mutable.
- Une sentinelle dédiée évite l'ambiguïté.

## Exercices

1. Écrire une fonction qui renvoie `None` si un nom est absent.
2. Corriger une valeur par défaut mutable avec `None`.
3. Distinguer une clé absente d'une clé valant `None`.
4. Ajouter une annotation `str | None` à une fonction.
5. Afficher le type d'une fonction qui n'a pas de `return`.
