# Chapitre 35 — Encapsulation et classes internes

## Objectifs

- Distinguer les conventions de visibilité en Python.
- Comprendre le *name mangling*.
- Limiter les attributs avec `__slots__`.
- Définir une classe à l'intérieur d'une autre.

---

## 1. Pas de `private` strict

Python n'a pas de mots-clés `private` ou `protected`. Il repose sur des
conventions :

| Nom | Convention | Accès |
|-----|-----------|-------|
| `nom` | public | partout |
| `_nom` | protégé | interne, mais accessible |
| `__nom` | privé (renommé) | via *name mangling* |

## 2. Attribut protégé `_`

```python
# Exemple : Attribut protégé _.
class Compte:
    def __init__(self, solde):
        self._solde = solde


c = Compte(100)
print(c._solde)
```

**Sortie attendue**

```text
100
```

Le préfixe `_` signale « ne touchez pas si vous n'êtes pas la classe ». Ce n'est
pas une protection technique.

## 3. Attribut privé `__`

```python
# Exemple : Attribut privé __.
class Compte:
    def __init__(self, solde):
        self.__solde = solde

    def consulter(self):
        return self.__solde


c = Compte(100)
print(c.consulter())
```

**Sortie attendue**

```text
100
```

L'attribut `__solde` est renommé en `_Compte__solde`. L'accès direct échoue :

```python
# Exemple : Attribut privé __.
print(c.__solde)
```

```text
AttributeError: 'Compte' object has no attribute '__solde'
```

On peut néanmoins y accéder avec le nom renommé :

```python
# Exemple : Attribut privé __.
print(c._Compte__solde)
```

**Sortie attendue**

```text
100
```

Le *name mangling* évite les collisions accidentelles, pas les accès malveillants.

## 4. Pourquoi `__` ?

Surtout pour éviter qu'une sous-classe écrase un attribut interne par accident.

```python
# Exemple : Pourquoi __.
class Base:
    def __init__(self):
        self.__valeur = 1

    def interne(self):
        return self.__valeur


class Enfant(Base):
    def __init__(self):
        super().__init__()
        self.__valeur = 2

    def afficher(self):
        return self.__valeur


e = Enfant()
print(e.interne())
print(e.afficher())
```

**Sortie attendue**

```text
1
2
```

Les deux `__valeur` deviennent `_Base__valeur` et `_Enfant__valeur` : ils ne se
confondent pas.

## 5. Encapsulation avec propriétés

La vraie encapsulation passe par une interface contrôlée.

```python
# Exemple : Encapsulation avec propriétés.
class Compte:
    def __init__(self, solde):
        self.solde = solde

    @property
    def solde(self):
        return self._solde

    @solde.setter
    def solde(self, valeur):
        if valeur < 0:
            raise ValueError("solde négatif")
        self._solde = valeur


c = Compte(100)
print(c.solde)
```

**Sortie attendue**

```text
100
```

```python
# Exemple : Encapsulation avec propriétés.
c.solde = -10
```

```text
ValueError: solde négatif
```

C'est cette approche qui protège réellement les invariants.

## 6. `__slots__`

Par défaut, un objet possède un dictionnaire `__dict__` pour ses attributs.
`__slots__` limite les attributs autorisés et réduit la mémoire.

```python
# Exemple : __slots__.
class Point:
    __slots__ = ("x", "y")

    def __init__(self, x, y):
        self.x = x
        self.y = y


p = Point(1, 2)
print(p.x, p.y)
```

**Sortie attendue**

```text
1 2
```

Ajouter un attribut non déclaré échoue :

```python
# Exemple : __slots__.
p.z = 3
```

```text
AttributeError: 'Point' object has no attribute 'z'
```

`__slots__` n'inclut pas `__dict__`. Ses sous-classes doivent aussi définir
`__slots__` si elles veulent rester économes.

## 7. Classes internes

Une classe peut être définie dans le corps d'une autre.

```python
# Exemple : Classes internes.
class Machine:
    class Produit:
        def __init__(self, nom):
            self.nom = nom

    def __init__(self):
        self.produit = Machine.Produit("Café")


m = Machine()
print(m.produit.nom)
```

**Sortie attendue**

```text
Café
```

On y accède par `Machine.Produit`. La classe interne n'a pas d'accès automatique
à l'instance externe : il faut passer une référence.

```python
# Exemple : Classes internes.
class Machine:
    class Produit:
        def __init__(self, nom):
            self.nom = nom

    def __init__(self, nom):
        self.produit = self.Produit(nom)


m = Machine("Snack")
print(m.produit.nom)
```

**Sortie attendue**

```text
Snack
```

Les classes internes servent à regrouper une structure étroitement liée. Ne les
utilisez pas pour masquer une complexité inutile.

## 8. Constantes de classe

```python
# Exemple : Constantes de classe.
class Distributeur:
    PIECES = (10, 20, 50, 100, 200)

    def accepte(self, piece):
        return piece in self.PIECES


d = Distributeur()
print(d.accepte(50))
print(d.accepte(30))
```

**Sortie attendue**

```text
True
False
```

Écrivez les constantes en majuscules. Un tuple est immuable, ce qui évite les
modifications accidentelles.

## 9. Pièges

1. Croire que `_` ou `__` protège réellement.
2. Accéder à `_Classe__attr` dans le code applicatif.
3. Utiliser `__slots__` puis hériter sans redéfinir `__slots__`.
4. Mettre des attributs dynamiques sur un objet avec `__slots__`.
5. Abuser des classes internes.
6. Exposer un dictionnaire interne mutable sans copie.

## 10. Exposition d'une collection

```python
# Exemple : Exposition d'une collection.
class Panier:
    def __init__(self):
        self._articles = []

    def ajouter(self, article):
        self._articles.append(article)

    @property
    def articles(self):
        return tuple(self._articles)


p = Panier()
p.ajouter("Café")
print(p.articles)
```

**Sortie attendue**

```text
('Café',)
```

Renvoyer un tuple empêche la modification externe directe.

## Points clés

- `_` est une convention, `__` déclenche le *name mangling*.
- L'encapsulation réelle passe par des propriétés et des méthodes.
- `__slots__` limite les attributs et économise la mémoire.
- Une classe interne regroupe une structure liée.
- Les constantes de classe s'écrivent en majuscules.
- Protégez les invariants via l'interface publique.

## Exercices

1. Créer une classe avec un attribut `_interne` et une propriété publique.
2. Observer le nom mangled d'un attribut `__secret`.
3. Ajouter `__slots__` à une classe `Point` et tester un attribut interdit.
4. Définir une classe interne `Ligne` dans une classe `Facture`.
5. Exposer une liste interne sous forme de tuple.
