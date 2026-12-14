# Chapitre 30 — Classes et objets

## Objectifs

- Définir une classe et créer des objets.
- Initialiser l'état avec `__init__`.
- Comprendre `self` et les attributs d'instance.
- Distinguer attributs d'instance et attributs de classe.
- Fournir une représentation lisible.

---

## 1. Définir une classe

```python
# Exemple : Définir une classe.
class Chien:
    def __init__(self, nom, age):
        self.nom = nom
        self.age = age

    def aboyer(self):
        return f"{self.nom} dit wouf"
```

`class` définit un type. `__init__` est appelé à la création. `self` représente
l'objet en cours.

## 2. Créer un objet

```python
# Exemple : Créer un objet.
rex = Chien("Rex", 3)
print(rex.nom)
print(rex.age)
print(rex.aboyer())
```

**Sortie attendue**

```text
Rex
3
Rex dit wouf
```

Chaque objet possède ses propres attributs.

```python
# Exemple : Créer un objet.
a = Chien("Rex", 3)
b = Chien("Milo", 5)
print(a.nom, b.nom)
print(a is b)
```

**Sortie attendue**

```text
Rex Milo
False
```

## 3. `self`

`self` est le premier paramètre des méthodes d'instance. Python le passe
automatiquement.

```python
# Exemple : self.
class Compteur:
    def __init__(self):
        self.valeur = 0

    def incrementer(self):
        self.valeur += 1
        return self.valeur


c = Compteur()
print(c.incrementer())
print(c.incrementer())
```

**Sortie attendue**

```text
1
2
```

Le nom `self` est une convention. Gardez-la.

## 4. Attributs d'instance

Ils sont créés dans `__init__` (ou plus tard) et appartiennent à l'objet.

```python
# Exemple : Attributs d'instance.
class Produit:
    def __init__(self, nom, prix):
        self.nom = nom
        self.prix = prix


p = Produit("Café", 1.50)
p.stock = 10
print(p.stock)
```

**Sortie attendue**

```text
10
```

Créer des attributs hors `__init__` est possible mais nuit à la lisibilité.

## 5. Attributs de classe

Ils sont partagés par toutes les instances.

```python
# Exemple : Attributs de classe.
class Chien:
    espece = "Canis familiaris"

    def __init__(self, nom):
        self.nom = nom


rex = Chien("Rex")
milo = Chien("Milo")
print(Chien.espece)
print(rex.espece)
print(milo.espece)
```

**Sortie attendue**

```text
Canis familiaris
Canis familiaris
Canis familiaris
```

Attention : affecter via une instance crée un attribut d'instance.

```python
# Exemple : Attributs de classe.
rex.espece = "Autre"
print(rex.espece)
print(milo.espece)
print(Chien.espece)
```

**Sortie attendue**

```text
Autre
Canis familiaris
Canis familiaris
```

Pour modifier l'attribut partagé, passez par la classe : `Chien.espece = ...`.

## 6. Compteur partagé

```python
# Exemple : Compteur partagé.
class Compteur:
    total = 0

    def __init__(self):
        Compteur.total += 1


Compteur()
Compteur()
print(Compteur.total)
```

**Sortie attendue**

```text
2
```

## 7. `__str__` et `__repr__`

- `__str__` : représentation lisible pour l'utilisateur.
- `__repr__` : représentation technique, idéalement reconstructible.

```python
# Exemple : __str__ et __repr__.
class Produit:
    def __init__(self, nom, prix):
        self.nom = nom
        self.prix = prix

    def __str__(self):
        return f"{self.nom} ({self.prix:.2f} €)"

    def __repr__(self):
        return f"Produit({self.nom!r}, {self.prix!r})"


p = Produit("Café", 1.5)
print(str(p))
print(repr(p))
```

**Sortie attendue**

```text
Café (1.50 €)
Produit('Café', 1.5)
```

Sans `__str__`, `print(p)` utilise `__repr__`. Sans les deux, Python affiche une
adresse mémoire.

## 8. `type` et `isinstance`

```python
# Exemple : type et isinstance.
p = Produit("Café", 1.5)
print(type(p))
print(isinstance(p, Produit))
```

**Sortie attendue**

```text
<class '__main__.Produit'>
True
```

Préférez `isinstance` à `type(...) == ...` : il gère l'héritage.

## 9. Documentation

```python
# Exemple : Documentation.
class Produit:
    """Représente un produit vendu par le distributeur."""

    def __init__(self, nom, prix):
        """Initialise un produit avec un nom et un prix en euros."""
        self.nom = nom
        self.prix = prix
```

`help(Produit)` affiche la docstring. Écrire la documentation au moment de la
définition évite de l'oublier.

## 10. Plusieurs objets, même classe

```python
# Exemple : Plusieurs objets, même classe.
produits = [
    Produit("Café", 1.50),
    Produit("Snack", 2.00),
]

for p in produits:
    print(f"{p.nom:<10}{p.prix:>5.2f} €")
```

**Sortie attendue**

```text
Café       1.50 €
Snack      2.00 €
```

## 11. Pièges

1. Oublier `self` dans la définition d'une méthode.
2. Confondre attribut de classe et attribut d'instance.
3. Définir un attribut mutable au niveau de la classe :

```python
class Panier:
    articles = []  # partagé par tous les paniers !

    def ajouter(self, article):
        self.articles.append(article)
```

Corrigez en initialisant dans `__init__` :

```python
# Exemple : Pièges.
class Panier:
    def __init__(self):
        self.articles = []
```

4. Modifier une classe au lieu d'une instance (ou l'inverse).
5. Utiliser `print` au lieu de `__str__` pour la représentation.

## 12. Mise en pratique

```python
class Compte:
    def __init__(self, titulaire, solde=0.0):
        # Attributs de l'instance.
        self.titulaire = titulaire
        self.solde = solde

    def deposer(self, montant):
        # Refuse les montants nuls ou négatifs.
        if montant <= 0:
            raise ValueError("montant invalide")
        self.solde += montant

    def __str__(self):
        # Représentation lisible du compte.
        return f"{self.titulaire} : {self.solde:.2f} €"


c = Compte("Alice")
c.deposer(50)
print(c)
```

**Sortie attendue**

```text
Alice : 50.00 €
```

## Projet — le distributeur

La classe `Produit` regroupe les données et le comportement d'un article.

```python
class Produit:
    def __init__(self, identifiant, nom, prix, stock):
        # Un produit connaît son identifiant, son nom, son prix et son stock.
        self.identifiant = identifiant
        self.nom = nom
        self.prix = prix
        self.stock = stock

    @property
    def disponible(self):
        # Propriété calculée : vrai s'il reste au moins un produit.
        return self.stock > 0

    def __str__(self):
        # Affiche le prix en euros.
        return f"{self.nom} : {self.prix / 100:.2f} €"


cafe = Produit(1, "Café", 150, 5)
print(cafe)
print(cafe.disponible)
```

**Sortie attendue**

```text
Café : 1.50 €
True
```

La classe `Distributeur` utilise ensuite ces objets pour le catalogue.

## Points clés

- Une classe définit un type ; un objet est une instance.
- `__init__` initialise l'état.
- `self` référence l'objet courant.
- Les attributs d'instance sont propres à chaque objet.
- Les attributs de classe sont partagés.
- `__str__` et `__repr__` améliorent l'affichage.
- Évitez les attributs mutables au niveau de la classe.

## Exercices

1. Créer une classe `Livre` avec titre et auteur.
2. Ajouter une méthode qui renvoie une description.
3. Implémenter `__str__` et `__repr__`.
4. Créer plusieurs objets et afficher leurs attributs.
5. Ajouter un compteur de classe qui compte les instances.
