# Chapitre 12 — Dictionnaires

## Objectifs

- Créer et manipuler des dictionnaires.
- Accéder aux valeurs sans provoquer de `KeyError`.
- Parcourir clés, valeurs et paires.
- Comprendre l'ordre d'insertion et les limitations.

---

## 1. Créer un dictionnaire

Un dictionnaire associe des **clés** hashables à des **valeurs**.

```python
# Exemple : Créer un dictionnaire.
personne = {
    "nom": "Alice",
    "age": 30,
    "ville": "Paris",
}

print(personne)
print(type(personne))
print(len(personne))
```

**Sortie attendue**

```text
{'nom': 'Alice', 'age': 30, 'ville': 'Paris'}
<class 'dict'>
3
```

Autres constructeurs :

```python
# Exemple : Créer un dictionnaire.
vide = {}
depuis_paires = dict([("a", 1), ("b", 2)])
depuis_mots_cles = dict(a=1, b=2)

print(depuis_paires)
print(depuis_mots_cles)
```

**Sortie attendue**

```text
{'a': 1, 'b': 2}
{'a': 1, 'b': 2}
```

## 2. Contraintes sur les clés

Les clés doivent être **hashables** : chaînes, nombres, tuples d'immuables,
`frozenset`. Une liste ne peut pas être clé.

```python
# Exemple : Contraintes sur les clés.
d = {(1, 2): "ok"}
print(d[(1, 2)])

d[[1, 2]] = "erreur"
```

**Sortie attendue**

```text
ok
```

puis

```text
TypeError: unhashable type: 'list'
```

Les clés sont uniques. Réaffecter une clé remplace la valeur.

## 3. Accéder aux valeurs

```python
# Exemple : Accéder aux valeurs.
personne = {"nom": "Alice", "age": 30}

print(personne["nom"])

print(personne["email"])
```

**Sortie attendue**

```text
Alice
```

puis

```text
KeyError: 'email'
```

Pour éviter l'exception, utilisez `get()` :

```python
# Exemple : Accéder aux valeurs.
print(personne.get("email"))
print(personne.get("email", "inconnu"))
```

**Sortie attendue**

```text
None
inconnu
```

`get()` ne modifie pas le dictionnaire. `setdefault()` le modifie si la clé
manque :

```python
# Exemple : Accéder aux valeurs.
personne.setdefault("email", "a@example.com")
print(personne)
```

**Sortie attendue**

```text
{'nom': 'Alice', 'age': 30, 'email': 'a@example.com'}
```

## 4. Ajouter et modifier

```python
# Exemple : Ajouter et modifier.
personne = {"nom": "Alice"}

personne["age"] = 30
personne["nom"] = "Alicia"
print(personne)
```

**Sortie attendue**

```text
{'nom': 'Alicia', 'age': 30}
```

Mise à jour en masse avec `update()` ou `|` :

```python
# Exemple : Ajouter et modifier.
personne = {"nom": "Alice", "age": 30}
personne.update({"age": 31, "ville": "Lyon"})
print(personne)

fusion = personne | {"pays": "France"}
print(fusion)
```

**Sortie attendue**

```text
{'nom': 'Alice', 'age': 31, 'ville': 'Lyon'}
{'nom': 'Alice', 'age': 31, 'ville': 'Lyon', 'pays': 'France'}
```

`|` (Python 3.9+) crée un nouveau dictionnaire. On peut aussi écrire
`{**a, **b}`.

## 5. Supprimer

```python
# Exemple : Supprimer.
d = {"a": 1, "b": 2, "c": 3}

print(d.pop("b"))
del d["a"]
print(d)
```

**Sortie attendue**

```text
2
{'c': 3}
```

- `pop(clé)` retire et renvoie la valeur ; `KeyError` si absente, sauf valeur
  par défaut fournie.
- `popitem()` retire et renvoie la dernière paire (LIFO).
- `del d[clé]` supprime la paire.
- `clear()` vide le dictionnaire.

```python
# Exemple : Supprimer.
d = {"a": 1, "b": 2}
print(d.popitem())
print(d)
```

**Sortie attendue**

```text
('b', 2)
{'a': 1}
```

## 6. Parcourir

```python
# Exemple : Parcourir.
d = {"a": 1, "b": 2}

for cle in d:
    print(cle)

for valeur in d.values():
    print(valeur)

for cle, valeur in d.items():
    print(cle, valeur)
```

**Sortie attendue**

```text
a
b
1
2
a 1
b 2
```

Itérer sur un dictionnaire donne les **clés** par défaut.

## 7. Vues dynamiques

`keys()`, `values()` et `items()` renvoient des vues, pas des listes. Elles
reflètent les modifications du dictionnaire.

```python
# Exemple : Vues dynamiques.
d = {"a": 1}
cles = d.keys()
d["b"] = 2
print(list(cles))
```

**Sortie attendue**

```text
['a', 'b']
```

## 8. Ordre d'insertion

Depuis Python 3.7, l'ordre d'insertion est garanti :

```python
# Exemple : Ordre d'insertion.
d = {}
d["z"] = 1
d["a"] = 2
print(list(d))
```

**Sortie attendue**

```text
['z', 'a']
```

Ce n'est pas un tri : c'est l'ordre d'ajout.

## 9. Dictionnaires imbriqués

```python
# Exemple : Dictionnaires imbriqués.
utilisateurs = {
    "alice": {"age": 30, "ville": "Paris"},
    "bob": {"age": 25, "ville": "Lyon"},
}

print(utilisateurs["alice"]["ville"])
utilisateurs["bob"]["age"] = 26
print(utilisateurs["bob"])
```

**Sortie attendue**

```text
Paris
{'age': 26, 'ville': 'Lyon'}
```

Accéder à une clé intermédiaire absente lève `KeyError`. Utilisez `get()` en
cascade si nécessaire.

## 10. Compréhensions de dictionnaire

```python
# Exemple : Compréhensions de dictionnaire.
carres = {n: n * n for n in range(4)}
print(carres)

inverse = {v: k for k, v in carres.items()}
print(inverse)
```

**Sortie attendue**

```text
{0: 0, 1: 1, 2: 4, 3: 9}
{0: 0, 1: 1, 4: 2, 9: 3}
```

## 11. Copier

```python
# Exemple : Copier.
a = {"x": [1, 2]}
b = a.copy()
b["x"].append(3)

print(a)
print(b)
print(a is b)
```

**Sortie attendue**

```text
{'x': [1, 2, 3]}
{'x': [1, 2, 3]}
False
```

La copie est superficielle. Pour une copie profonde :

```python
# Exemple : Copier.
import copy

a = {"x": [1, 2]}
b = copy.deepcopy(a)
b["x"].append(3)
print(a)
print(b)
```

**Sortie attendue**

```text
{'x': [1, 2]}
{'x': [1, 2, 3]}
```

## 12. Mesurer et vérifier

```python
# Exemple : Mesurer et vérifier.
d = {"a": 1, "b": 2}
print("a" in d)
print("z" in d)
print(len(d))
```

**Sortie attendue**

```text
True
False
2
```

`in` teste les clés. Pour tester une valeur, utilisez `x in d.values()`.

## 13. Pièges

1. `d["absente"]` lève `KeyError` ; préférez `get()`.
2. Une clé mutable (liste) est refusée.
3. Itérer sur un dict donne les clés, pas les paires.
4. Modifier un dictionnaire pendant une itération directe peut lever
   `RuntimeError`. Parcourez `list(d.items())`.
5. `copy()` est superficiel.
6. `{}` est un dictionnaire, pas un ensemble.

## Projet — le distributeur

Le stock des pièces est un dictionnaire `{centimes: nombre}`.

```python
# Stock de pièces : clé = valeur en centimes, valeur = nombre de pièces.
stock = {10: 20, 20: 15, 50: 10, 100: 8, 200: 5}

# get évite KeyError et renvoie 0 si la pièce n'existe pas.
print(stock.get(50, 0))
print(stock.get(500, 0))

# On retire une pièce de 50 centimes.
stock[50] -= 1
print(stock[50])
```

**Sortie attendue**

```text
10
0
9
```

`get` renvoie une valeur par défaut au lieu de lever `KeyError`.

## Points clés

- Un dictionnaire associe des clés hashables à des valeurs.
- `get()` et `setdefault()` évitent les `KeyError`.
- `items()` donne les paires clé/valeur.
- L'ordre d'insertion est conservé depuis Python 3.7.
- `|` et `{**a, **b}` fusionnent des dictionnaires.
- Les vues sont dynamiques.
- La copie par défaut est superficielle.

## Exercices

1. Compter les occurrences des mots d'une phrase avec un dictionnaire.
2. Fusionner deux dictionnaires sans écraser les clés existantes.
3. Inverser un dictionnaire (valeurs uniques).
4. Parcourir un dictionnaire imbriqué et afficher les villes.
5. Copier un dictionnaire imbriqué, modifier la copie et observer l'original.
