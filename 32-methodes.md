# Chapitre 32 — Méthodes d'instance, de classe et statiques

## Objectifs

- Distinguer les trois types de méthodes.
- Choisir le bon décorateur.
- Créer des constructeurs alternatifs.
- Regrouper des fonctions utilitaires dans une classe.

---

## 1. Méthode d'instance

Elle reçoit `self` et travaille sur un objet précis.

```python
# Exemple : Méthode d'instance.
class Produit:
    def __init__(self, nom, prix):
        self.nom = nom
        self.prix = prix

    def description(self):
        return f"{self.nom} : {self.prix:.2f} €"


p = Produit("Café", 1.5)
print(p.description())
```

**Sortie attendue**

```text
Café : 1.50 €
```

## 2. Méthode de classe

Décorée par `@classmethod`, elle reçoit la classe (`cls`), pas l'instance.

```python
# Exemple : Méthode de classe.
class Produit:
    def __init__(self, nom, prix):
        self.nom = nom
        self.prix = prix

    @classmethod
    def depuis_chaine(cls, texte):
        nom, prix = texte.split(":")
        return cls(nom, float(prix))


p = Produit.depuis_chaine("Café:1.5")
print(p.nom, p.prix)
```

**Sortie attendue**

```text
Café 1.5
```

`cls` permet à l'héritage de fonctionner : une sous-classe qui appelle
`depuis_chaine` obtient une instance de la sous-classe.

```python
# Exemple : Méthode de classe.
class ProduitBio(Produit):
    pass


b = ProduitBio.depuis_chaine("Thé:3.0")
print(type(b).__name__)
```

**Sortie attendue**

```text
ProduitBio
```

## 3. Méthode statique

Décorée par `@staticmethod`, elle ne reçoit ni `self` ni `cls`. C'est une fonction
rangée dans la classe pour des raisons d'organisation.

```python
# Exemple : Méthode statique.
class Produit:
    @staticmethod
    def tva(prix, taux=0.20):
        return prix * taux


print(Produit.tva(10))
print(Produit.tva(10, 0.10))
```

**Sortie attendue**

```text
2.0
1.0
```

## 4. Comparaison

| Type | Premier argument | Accès typique |
|------|------------------|---------------|
| instance | `self` | `objet.methode()` |
| classe | `cls` | `Classe.methode()` |
| statique | aucun | `Classe.methode()` |

Les trois sont accessibles via la classe ou l'instance, mais l'usage recommandé
dépend du besoin.

## 5. Constructeurs alternatifs

Un `@classmethod` sert souvent à proposer une autre façon de construire un objet.

```python
# Exemple : Constructeurs alternatifs.
from datetime import datetime


class Evenement:
    def __init__(self, nom, date):
        self.nom = nom
        self.date = date

    @classmethod
    def depuis_iso(cls, nom, texte):
        return cls(nom, datetime.fromisoformat(texte))


e = Evenement.depuis_iso("Réunion", "2026-01-15T10:30:00")
print(e.nom, e.date.year)
```

**Sortie attendue**

```text
Réunion 2026
```

On trouve ce schéma dans la bibliothèque standard (`dict.fromkeys`,
`datetime.fromtimestamp`, etc.).

## 6. Compteur de classe

```python
# Exemple : Compteur de classe.
class Produit:
    total = 0

    def __init__(self, nom):
        self.nom = nom
        Produit.total += 1

    @classmethod
    def combien(cls):
        return cls.total


Produit("Café")
Produit("Snack")
print(Produit.combien())
```

**Sortie attendue**

```text
2
```

## 7. Quand utiliser quoi

- Méthode d'instance : comportement dépendant de l'objet.
- Méthode de classe : comportement lié à la classe ou à la construction.
- Méthode statique : utilitaire sans lien avec l'état.

Si une méthode n'utilise pas `self`, demandez-vous si elle doit être statique,
de classe, ou simplement une fonction au niveau du module.

## 8. Pièges

1. Décorer une méthode qui utilise `self` avec `@staticmethod`.
2. Utiliser `@classmethod` quand une méthode statique suffit.
3. Oublier `cls` dans une méthode de classe.
4. Mettre trop de logique métier dans des méthodes statiques.
5. Croire qu'une méthode statique est plus rapide : ce n'est pas le critère.

## 9. Mise en pratique

```python
class Montant:
    def __init__(self, centimes):
        # Stocke toujours des centimes.
        self.centimes = centimes

    @classmethod
    def depuis_euros(cls, euros):
        # Constructeur alternatif : convertit les euros en centimes.
        return cls(round(euros * 100))

    @staticmethod
    def formater(centimes):
        # Fonction utilitaire indépendante de l'instance.
        return f"{centimes / 100:.2f} €"

    def __str__(self):
        # Utilise le formatage statique.
        return self.formater(self.centimes)


m = Montant.depuis_euros(1.5)
print(m)
print(Montant.formater(80))
```

**Sortie attendue**

```text
1.50 €
0.80 €
```

## Points clés

- `self` pour l'instance, `cls` pour la classe, rien pour le statique.
- `@classmethod` est idéal pour les constructeurs alternatifs.
- `@staticmethod` regroupe un utilitaire sans état.
- `cls` respecte l'héritage.
- N'ajoutez une méthode à une classe que si elle y a sa place.

## Exercices

1. Ajouter un constructeur alternatif `depuis_dict` à une classe.
2. Écrire une méthode statique de conversion euros/centimes.
3. Compter les instances avec une méthode de classe.
4. Vérifier qu'un constructeur alternatif fonctionne sur une sous-classe.
5. Transformer une fonction utilitaire en méthode statique.
