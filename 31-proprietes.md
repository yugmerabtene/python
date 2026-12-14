# Chapitre 31 — Propriétés

## Objectifs

- Encapsuler un attribut derrière un accès contrôlé.
- Utiliser `@property`, le setter et le deleter.
- Calculer une valeur à la volée.
- Valider les données à l'affectation.

---

## 1. Le problème

Un attribut public peut recevoir n'importe quelle valeur.

```python
# Exemple : Le problème.
class Produit:
    def __init__(self, prix):
        self.prix = prix


p = Produit(1.50)
p.prix = -5
print(p.prix)
```

**Sortie attendue**

```text
-5
```

Un prix négatif n'a pas de sens. Une propriété permet de contrôler la lecture et
l'écriture sans changer l'interface (`p.prix` reste un attribut).

## 2. Première approche : getter / setter

```python
# Exemple : Première approche : getter / setter.
class Produit:
    def __init__(self, prix):
        self.set_prix(prix)

    def get_prix(self):
        return self._prix

    def set_prix(self, valeur):
        if valeur < 0:
            raise ValueError("prix négatif")
        self._prix = valeur
```

Le préfixe `_` signale un attribut interne par convention.

## 3. `@property`

```python
# Exemple : @property.
class Produit:
    def __init__(self, prix):
        self.prix = prix

    @property
    def prix(self):
        return self._prix

    @prix.setter
    def prix(self, valeur):
        if valeur < 0:
            raise ValueError("prix négatif")
        self._prix = valeur


p = Produit(1.50)
print(p.prix)
```

**Sortie attendue**

```text
1.5
```

L'affectation passe par le setter :

```python
# Exemple : @property.
p.prix = 2.00
print(p.prix)
```

**Sortie attendue**

```text
2.0
```

```python
# Exemple : @property.
p.prix = -1
```

```text
ValueError: prix négatif
```

## 4. Attribut en lecture seule

Fournir seulement le getter rend l'attribut non modifiable.

```python
# Exemple : Attribut en lecture seule.
class Cercle:
    def __init__(self, rayon):
        self._rayon = rayon

    @property
    def rayon(self):
        return self._rayon

    @property
    def aire(self):
        return 3.14159 * self._rayon ** 2


c = Cercle(2)
print(c.aire)
```

**Sortie attendue**

```text
12.56636
```

Tenter `c.rayon = 5` lève `AttributeError`.

## 5. Propriété calculée

`aire` n'est pas stockée : elle est recalculée à chaque accès.

```python
# Exemple : Propriété calculée.
class Rectangle:
    def __init__(self, largeur, hauteur):
        self.largeur = largeur
        self.hauteur = hauteur

    @property
    def aire(self):
        return self.largeur * self.hauteur


r = Rectangle(3, 4)
print(r.aire)
r.largeur = 5
print(r.aire)
```

**Sortie attendue**

```text
12
20
```

La valeur reste cohérente après modification.

## 6. Deleter

```python
# Exemple : Deleter.
class Produit:
    def __init__(self, prix):
        self._prix = prix

    @property
    def prix(self):
        return self._prix

    @prix.setter
    def prix(self, valeur):
        if valeur < 0:
            raise ValueError("prix négatif")
        self._prix = valeur

    @prix.deleter
    def prix(self):
        del self._prix
```

Le deleter est rarement nécessaire. Il sert quand la suppression a un sens métier.

## 7. Validation croisée

```python
# Exemple : Validation croisée.
class Plage:
    def __init__(self, debut, fin):
        self.debut = debut
        self.fin = fin

    @property
    def debut(self):
        return self._debut

    @debut.setter
    def debut(self, valeur):
        if hasattr(self, "_fin") and valeur > self._fin:
            raise ValueError("debut > fin")
        self._debut = valeur

    @property
    def fin(self):
        return self._fin

    @fin.setter
    def fin(self, valeur):
        if hasattr(self, "_debut") and valeur < self._debut:
            raise ValueError("fin < debut")
        self._fin = valeur
```

Les setters se protègent mutuellement quel que soit l'ordre d'initialisation.

## 8. Ne pas exposer l'attribut interne

Évitez de mélanger `_prix` et `prix` dans le reste du code. Utilisez la propriété
publique partout.

```python
p = Produit(1.50)
print(p.prix)      # correct
# print(p._prix)   # interne, à éviter
```

## 9. `@property` et performance

Une propriété s'exécute à chaque accès. Si le calcul est coûteux et le résultat
stable, calculez-le une fois et mettez-le en cache.

```python
# Exemple : @property et performance.
from functools import cached_property


class Statistiques:
    def __init__(self, valeurs):
        self.valeurs = valeurs

    @cached_property
    def moyenne(self):
        print("calcul")
        return sum(self.valeurs) / len(self.valeurs)


s = Statistiques([1, 2, 3])
print(s.moyenne)
print(s.moyenne)
```

**Sortie attendue**

```text
calcul
2.0
2.0
```

Le calcul n'a lieu qu'une fois. Le cache ne se réinitialise pas automatiquement
si la liste change de contenu : `s.moyenne` reste l'ancienne valeur. Pour forcer
un nouveau calcul, supprimez le cache avec `del s.moyenne`.

## 10. Pièges

1. Définir un setter sans getter (construction invalide).
2. Récursion infinie :

```python
class A:
    @property
    def x(self):
        return self.x  # récursion
```

Utilisez un attribut interne `self._x`.
3. Mélanger accès public et interne.
4. Utiliser une propriété pour un simple stockage sans validation.
5. Croire que `_` rend l'attribut privé : c'est une convention.

## 11. Mise en pratique

```python
class Stock:
    def __init__(self, quantite=0):
        # Affecte via le setter pour valider la valeur.
        self.quantite = quantite

    @property
    def quantite(self):
        # Lecture de l'attribut protégé.
        return self._quantite

    @quantite.setter
    def quantite(self, valeur):
        # Refuse les quantités négatives.
        if valeur < 0:
            raise ValueError("quantité négative")
        self._quantite = valeur

    @property
    def disponible(self):
        # Propriété calculée à partir de la quantité.
        return self._quantite > 0


s = Stock(3)
print(s.disponible)
s.quantite = 0
print(s.disponible)
```

**Sortie attendue**

```text
True
False
```

## Points clés

- Une propriété contrôle l'accès sans changer l'interface.
- `@property` définit le getter.
- `@x.setter` définit le setter.
- `@x.deleter` définit la suppression.
- Une propriété calculée reste cohérente.
- `cached_property` met en cache un calcul coûteux.
- `_` est une convention, pas une protection réelle.

## Exercices

1. Créer une propriété `age` qui refuse les valeurs négatives.
2. Ajouter une propriété calculée `aire` à un rectangle.
3. Rendre un attribut en lecture seule.
4. Valider que `debut <= fin` dans une classe `Plage`.
5. Mettre en cache une moyenne avec `cached_property`.
