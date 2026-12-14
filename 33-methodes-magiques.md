# Chapitre 33 — Méthodes magiques

## Objectifs

- Comprendre le protocole des méthodes spéciales.
- Rendre un objet iterable, indexable et comparable.
- Définir l'addition et l'appel.
- Savoir quand ne pas les redéfinir.

---

## 1. Principe

Les méthodes magiques (ou dunder, pour *double underscore*) commencent et
finissent par `__`. Python les appelle automatiquement selon le contexte.

```python
# Exemple : Principe.
class Livre:
    def __init__(self, titre):
        self.titre = titre

    def __str__(self):
        return f"Livre : {self.titre}"


print(Livre("Python"))
```

**Sortie attendue**

```text
Livre : Python
```

`print` appelle `__str__`, pas la méthode directement.

## 2. `__repr__` et `__str__`

```python
# Exemple : __repr__ et __str__.
class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __repr__(self):
        return f"Point({self.x}, {self.y})"

    def __str__(self):
        return f"({self.x}, {self.y})"


p = Point(2, 3)
print(repr(p))
print(str(p))
```

**Sortie attendue**

```text
Point(2, 3)
(2, 3)
```

Dans une liste, c'est `__repr__` qui s'affiche.

## 3. `__len__` et `__bool__`

```python
# Exemple : __len__ et __bool__.
class Panier:
    def __init__(self):
        self.articles = []

    def ajouter(self, article):
        self.articles.append(article)

    def __len__(self):
        return len(self.articles)

    def __bool__(self):
        return len(self.articles) > 0


p = Panier()
print(len(p))
print(bool(p))
p.ajouter("Café")
print(len(p))
print(bool(p))
```

**Sortie attendue**

```text
0
False
1
True
```

Sans `__bool__`, Python utilise `__len__` : un objet de longueur nulle est faux.

## 4. `__getitem__`

```python
# Exemple : __getitem__.
class Panier:
    def __init__(self, articles):
        self.articles = articles

    def __getitem__(self, index):
        return self.articles[index]


p = Panier(["Café", "Snack", "Eau"])
print(p[0])
print(p[-1])
```

**Sortie attendue**

```text
Café
Eau
```

Si l'index est un slice, `self.articles[index]` fonctionne aussi.

## 5. `__iter__`

```python
# Exemple : __iter__.
class Panier:
    def __init__(self, articles):
        self.articles = articles

    def __iter__(self):
        return iter(self.articles)


p = Panier(["Café", "Snack"])
for article in p:
    print(article)
```

**Sortie attendue**

```text
Café
Snack
```

Un objet qui implémente `__iter__` devient iterable. `__getitem__` seul suffit
aussi à l'itération dans l'ancien protocole, mais `__iter__` est explicite.

## 6. `__contains__`

```python
# Exemple : __contains__.
class Panier:
    def __init__(self, articles):
        self.articles = articles

    def __contains__(self, article):
        return article in self.articles


p = Panier(["Café", "Snack"])
print("Café" in p)
print("Thé" in p)
```

**Sortie attendue**

```text
True
False
```

## 7. `__eq__` et `__hash__`

```python
# Exemple : __eq__ et __hash__.
class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __eq__(self, autre):
        if not isinstance(autre, Point):
            return NotImplemented
        return self.x == autre.x and self.y == autre.y


print(Point(1, 2) == Point(1, 2))
print(Point(1, 2) == Point(3, 4))
```

**Sortie attendue**

```text
True
False
```

Quand vous définissez `__eq__`, Python rend l'objet non hashable par défaut
(`__hash__ = None`). Pour l'utiliser dans un `set` ou comme clé de dictionnaire,
définissez `__hash__` de façon cohérente :

```python
# Exemple : __eq__ et __hash__.
class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __eq__(self, autre):
        if not isinstance(autre, Point):
            return NotImplemented
        return (self.x, self.y) == (autre.x, autre.y)

    def __hash__(self):
        return hash((self.x, self.y))
```

Règle : deux objets égaux doivent avoir le même hash. Deux objets différents
peuvent avoir le même hash (collision), c'est permis.

## 8. `__add__`

```python
# Exemple : __add__.
class Vecteur:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __add__(self, autre):
        return Vecteur(self.x + autre.x, self.y + autre.y)

    def __repr__(self):
        return f"Vecteur({self.x}, {self.y})"


print(Vecteur(1, 2) + Vecteur(3, 4))
```

**Sortie attendue**

```text
Vecteur(4, 6)
```

Pour un opérande à gauche d'un autre type, définissez `__radd__`.

## 9. `__call__`

```python
# Exemple : __call__.
class Multiplicateur:
    def __init__(self, facteur):
        self.facteur = facteur

    def __call__(self, valeur):
        return valeur * self.facteur


double = Multiplicateur(2)
print(double(21))
```

**Sortie attendue**

```text
42
```

Un objet devient appelable comme une fonction.

## 10. `__enter__` et `__exit__`

```python
# Exemple : __enter__ et __exit__.
class Ressource:
    def __enter__(self):
        print("ouverture")
        return self

    def __exit__(self, exc_type, exc, tb):
        print("fermeture")
        return False


with Ressource():
    print("utilisation")
```

**Sortie attendue**

```text
ouverture
utilisation
fermeture
```

`with` appelle `__enter__` puis `__exit__`, même en cas d'erreur. Retourner `True`
dans `__exit__` étouffe l'exception ; c'est rarement souhaitable.

## 11. Comparaisons

```python
# Exemple : Comparaisons.
class Version:
    def __init__(self, numero):
        self.numero = numero

    def __lt__(self, autre):
        return self.numero < autre.numero


print(Version(1) < Version(2))
print(Version(2) < Version(1))
```

**Sortie attendue**

```text
True
False
```

`functools.total_ordering` génère les autres comparaisons à partir de `__eq__` et
d'un opérateur d'ordre.

## 12. Pièges

1. Redéfinir `__eq__` sans `__hash__` puis utiliser l'objet dans un `set`.
2. Retourner `NotImplemented` écrit `NotImplementedError` : ce n'est pas la même
   chose.
3. `__repr__` doit rester sans effet de bord.
4. `__len__` doit renvoyer un entier positif ou nul.
5. Les méthodes magiques se définissent sur la classe, pas sur l'instance.
6. Ne faites pas d'operator overloading sans logique claire.

## 13. Mise en pratique

```python
class Stock:
    def __init__(self):
        # Dictionnaire interne nom -> quantité.
        self._produits = {}

    def __setitem__(self, nom, quantite):
        # Permet s["Café"] = 10.
        self._produits[nom] = quantite

    def __getitem__(self, nom):
        # Permet s["Café"].
        return self._produits[nom]

    def __contains__(self, nom):
        # Permet "Café" in s.
        return nom in self._produits

    def __len__(self):
        # Permet len(s).
        return len(self._produits)


s = Stock()
s["Café"] = 10
print(s["Café"])
print("Café" in s)
print(len(s))
```

**Sortie attendue**

```text
10
True
1
```

## Points clés

- Les méthodes magiques s'appellent via la syntaxe du langage.
- `__str__` pour l'utilisateur, `__repr__` pour le développeur.
- `__len__`, `__iter__`, `__getitem__` et `__contains__` rendent un objet
  naturel.
- `__eq__` et `__hash__` vont ensemble.
- `__call__` rend un objet appelable.
- `__enter__` / `__exit__` implémentent `with`.

## Exercices

1. Rendre une classe `Panier` iterable et indexable.
2. Définir `__eq__` et `__hash__` sur une classe `Point`.
3. Faire de l'operator overloading sur `+` pour additionner deux vecteurs.
4. Créer un objet appelable qui applique une remise.
5. Écrire un context manager qui mesure une durée.
