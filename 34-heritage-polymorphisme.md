# Chapitre 34 — Héritage et polymorphisme

## Objectifs

- Faire hériter une classe d'une autre.
- Appeler le constructeur parent avec `super()`.
- Redéfinir une méthode et l'utiliser polymorphiquement.
- Comprendre l'ordre de résolution (MRO).
- Définir des classes abstraites.

---

## 1. Héritage simple

```python
# Exemple : Héritage simple.
class Animal:
    def __init__(self, nom):
        self.nom = nom

    def parler(self):
        return "..."


class Chien(Animal):
    def parler(self):
        return "Wouf"


rex = Chien("Rex")
print(rex.nom)
print(rex.parler())
```

**Sortie attendue**

```text
Rex
Wouf
```

`Chien` hérite de `Animal` : il possède `nom` et une version propre de `parler`.

## 2. `super()`

```python
# Exemple : super().
class Animal:
    def __init__(self, nom):
        self.nom = nom


class Chien(Animal):
    def __init__(self, nom, race):
        super().__init__(nom)
        self.race = race


rex = Chien("Rex", "Berger")
print(rex.nom, rex.race)
```

**Sortie attendue**

```text
Rex Berger
```

`super()` évite de répéter le nom de la classe parente et fonctionne avec
l'héritage multiple.

## 3. Redéfinition (override)

```python
# Exemple : Redéfinition (override).
class Animal:
    def crier(self):
        return "un bruit"


class Chat(Animal):
    def crier(self):
        return "Miaou"


a = Animal()
c = Chat()
print(a.crier())
print(c.crier())
```

**Sortie attendue**

```text
un bruit
Miaou
```

On peut appeler la version parente avec `super().crier()`.

## 4. Polymorphisme

Une même instruction produit des comportements différents selon l'objet.

```python
# Exemple : Polymorphisme.
class Chien(Animal):
    def crier(self):
        return "Wouf"


class Chat(Animal):
    def crier(self):
        return "Miaou"


for animal in [Chien(), Chat()]:
    print(animal.crier())
```

**Sortie attendue**

```text
Wouf
Miaou
```

Le code appelant ne connaît que l'interface `crier`. C'est l'intérêt principal de
l'héritage.

## 5. `isinstance` et `issubclass`

```python
# Exemple : isinstance et issubclass.
rex = Chien()
print(isinstance(rex, Chien))
print(isinstance(rex, Animal))
print(issubclass(Chien, Animal))
```

**Sortie attendue**

```text
True
True
True
```

Préférez `isinstance` à une comparaison exacte de type.

## 6. MRO

Avec plusieurs parents, Python suit un ordre de résolution des méthodes.

```python
# Exemple : MRO.
class A:
    pass


class B(A):
    pass


class C(A):
    pass


class D(B, C):
    pass


print([c.__name__ for c in D.__mro__])
```

**Sortie attendue**

```text
['D', 'B', 'C', 'A', 'object']
```

`D.__mro__` donne l'ordre de recherche. `super()` suit cet ordre.

Un exemple avec méthode :

```python
# Exemple : MRO.
class A:
    def qui(self):
        return "A"


class B(A):
    def qui(self):
        return "B"


class C(A):
    def qui(self):
        return "C"


class D(B, C):
    pass


print(D().qui())
```

**Sortie attendue**

```text
B
```

## 7. Héritage multiple

```python
# Exemple : Héritage multiple.
class Nageur:
    def nager(self):
        return "je nage"


class Volant:
    def voler(self):
        return "je vole"


class Canard(Nageur, Volant):
    pass


c = Canard()
print(c.nager())
print(c.voler())
```

**Sortie attendue**

```text
je nage
je vole
```

Utilisez l'héritage multiple avec parcimonie. Les *mixins* (petites classes de
comportement) sont un usage courant.

## 8. Classes abstraites

```python
# Exemple : Classes abstraites.
from abc import ABC, abstractmethod


class Forme(ABC):
    @abstractmethod
    def aire(self):
        ...


class Carre(Forme):
    def __init__(self, cote):
        self.cote = cote

    def aire(self):
        return self.cote ** 2


print(Carre(3).aire())
```

**Sortie attendue**

```text
9
```

Instancier `Forme` directement lève `TypeError`. Une sous-classe doit implémenter
toutes les méthodes abstraites.

## 9. Héritage et constructeurs

```python
# Exemple : Héritage et constructeurs.
class Produit:
    def __init__(self, nom, prix):
        self.nom = nom
        self.prix = prix

    def __str__(self):
        return f"{self.nom} ({self.prix:.2f} €)"


class ProduitBio(Produit):
    def __init__(self, nom, prix, label):
        super().__init__(nom, prix)
        self.label = label

    def __str__(self):
        return f"{super().__str__()} [{self.label}]"


print(ProduitBio("Thé", 3.0, "AB"))
```

**Sortie attendue**

```text
Thé (3.00 €) [AB]
```

`super().__str__()` réutilise la représentation parente.

## 10. Pièges

1. Oublier `super().__init__()` et perdre les attributs parentes.
2. Redéfinir une méthode en changeant sa signature de façon incompatible.
3. Abuser de l'héritage pour réutiliser du code : préférez parfois la
   composition.
4. Créer des hiérarchies profondes difficiles à suivre.
5. Confondre `isinstance` et `type(...) == ...`.
6. Utiliser l'héritage multiple sans comprendre le MRO.

## 11. Composition plutôt qu'héritage

Si la relation n'est pas « est un », utilisez la composition :

```python
# Exemple : Composition plutôt qu'héritage.
class Moteur:
    def demarrer(self):
        return "vroum"


class Voiture:
    def __init__(self):
        self.moteur = Moteur()

    def demarrer(self):
        return self.moteur.demarrer()


print(Voiture().demarrer())
```

**Sortie attendue**

```text
vroum
```

Une voiture **a** un moteur ; elle n'**est pas** un moteur.

## 12. Mise en pratique

```python
class Employe:
    def __init__(self, nom, salaire):
        # Attributs communs aux employés.
        self.nom = nom
        self.salaire = salaire

    def paie(self):
        # Salaire de base.
        return self.salaire


class Manager(Employe):
    def __init__(self, nom, salaire, prime):
        # Réutilise l'initialisation de la classe parente.
        super().__init__(nom, salaire)
        self.prime = prime

    def paie(self):
        # Salaire de base + prime.
        return super().paie() + self.prime


for e in [Employe("Alice", 2000), Manager("Bob", 2500, 500)]:
    # Le même appel paie() se comporte différemment selon la classe.
    print(f"{e.nom} : {e.paie()} €")
```

**Sortie attendue**

```text
Alice : 2000 €
Bob : 3000 €
```

## Points clés

- `class Enfant(Parent)` établit l'héritage.
- `super()` appelle la classe parente selon le MRO.
- Redéfinir une méthode permet le polymorphisme.
- `isinstance` gère l'héritage.
- Les classes abstraites imposent un contrat.
- Préférez la composition quand la relation n'est pas « est un ».

## Exercices

1. Créer `Animal`, puis `Chien` et `Chat` qui redéfinissent `parler`.
2. Ajouter un attribut spécifique à une sous-classe avec `super().__init__`.
3. Afficher le MRO d'une classe à héritage multiple.
4. Écrire une classe abstraite `Forme` avec `aire` et `perimetre`.
5. Remplacer un héritage par une composition.
