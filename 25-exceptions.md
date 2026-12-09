# Chapitre 25 — Exceptions et `try` / `except`

## Objectifs

- Intercepter et traiter les erreurs proprement.
- Utiliser `else`, `finally` et `raise`.
- Créer des exceptions métier.
- Distinguer les bonnes et les mauvaises pratiques.

---

## 1. Pourquoi les exceptions ?

Une exception signale qu'une opération a échoué. Non traitée, elle interrompt le
programme et affiche une trace.

```python
# Exemple : Pourquoi les exceptions.
print(10 / 0)
```

```text
Traceback (most recent call last):
  ...
ZeroDivisionError: division by zero
```

Plutôt que de laisser le programme s'arrêter, on peut réagir.

## 2. `try` / `except`

```python
# Exemple : try / except.
try:
    resultat = 10 / 0
except ZeroDivisionError:
    print("division impossible")
```

**Sortie attendue**

```text
division impossible
```

Le bloc `try` contient le code risqué ; `except` traite l'erreur.

## 3. Plusieurs exceptions

```python
# Exemple : Plusieurs exceptions.
try:
    valeur = int("abc")
except (ValueError, TypeError) as e:
    print(type(e).__name__, e)
```

**Sortie attendue**

```text
ValueError invalid literal for int() with base 10: 'abc'
```

On peut aussi utiliser plusieurs blocs `except` :

```python
# Exemple : Plusieurs exceptions.
try:
    x = int("abc")
except ValueError:
    print("valeur invalide")
except TypeError:
    print("type invalide")
```

**Sortie attendue**

```text
valeur invalide
```

L'ordre compte : un `except` plus général doit venir après les plus spécifiques.

## 4. `else` et `finally`

- `else` s'exécute si aucune exception n'a eu lieu.
- `finally` s'exécute toujours.

```python
# Exemple : else et finally.
try:
    x = int("42")
except ValueError:
    print("erreur")
else:
    print("succès", x)
finally:
    print("fin")
```

**Sortie attendue**

```text
succès 42
fin
```

`finally` sert à libérer une ressource :

```python
# Exemple : else et finally.
f = open("data.txt", "w")
try:
    f.write("bonjour")
finally:
    f.close()
```

L'usage de `with` est préférable (voir plus bas).

## 5. Lever une exception

```python
# Exemple : Lever une exception.
def racine(x):
    if x < 0:
        raise ValueError("x doit être positif")
    return x ** 0.5


racine(-1)
```

```text
ValueError: x doit être positif
```

Relancer l'exception courante :

```python
# Exemple : Lever une exception.
try:
    int("abc")
except ValueError:
    print("journalisation")
    raise
```

`raise` seul relance l'exception d'origine, en conservant la trace.

## 6. Chaîner les exceptions

```python
# Exemple : Chaîner les exceptions.
try:
    int("abc")
except ValueError as e:
    raise RuntimeError("conversion impossible") from e
```

La cause d'origine reste accessible via `__cause__` et apparaît dans la trace.

## 7. Exception personnalisée

```python
# Exemple : Exception personnalisée.
class StockInsuffisant(Exception):
    def __init__(self, produit, reste):
        super().__init__(f"{produit} : stock insuffisant ({reste})")
        self.produit = produit
        self.reste = reste


try:
    raise StockInsuffisant("Café", 0)
except StockInsuffisant as e:
    print(e)
    print(e.produit)
```

**Sortie attendue**

```text
Café : stock insuffisant (0)
Café
```

Une exception métier rend le code plus lisible qu'un simple `ValueError`
générique.

## 8. Hiérarchie

```text
BaseException
├── SystemExit
├── KeyboardInterrupt
├── GeneratorExit
└── Exception
    ├── ArithmeticError
    │   └── ZeroDivisionError
    ├── LookupError
    │   ├── IndexError
    │   └── KeyError
    ├── ValueError
    ├── TypeError
    ├── OSError
    └── ...
```

N'attrapez pas `BaseException` : cela intercepte aussi `KeyboardInterrupt` et
`SystemExit`.

## 9. Exceptions courantes

| Exception | Cause typique |
|-----------|---------------|
| `ValueError` | valeur correcte en type mais invalide |
| `TypeError` | type incompatible |
| `KeyError` | clé absente d'un dictionnaire |
| `IndexError` | indice hors bornes |
| `ZeroDivisionError` | division par zéro |
| `FileNotFoundError` | fichier absent |
| `AttributeError` | attribut inexistant |
| `ImportError` | import impossible |
| `NameError` | nom non défini |

## 10. `except` nu : à éviter

```python
# Exemple : except nu : à éviter.
try:
    ...
except:
    pass
```

Ce code masque toutes les erreurs, y compris les erreurs de programmation. Il rend
le débogage très difficile.

Préférez :

```python
# Exemple : except nu : à éviter.
try:
    ...
except ValueError:
    ...
```

Si vous devez vraiment attraper tout, utilisez `except Exception:` et
journalisez.

## 11. EAFP et LBYL

- **LBYL** (Look Before You Leap) : vérifier avant d'agir.
- **EAFP** (Easier to Ask Forgiveness than Permission) : essayer et traiter
  l'erreur.

```python
d = {"cle": 42}

# LBYL
if "cle" in d:
    valeur = d["cle"]
else:
    valeur = None

# EAFP
try:
    valeur = d["cle"]
except KeyError:
    valeur = None

print(valeur)
```

En Python, EAFP est souvent idiomatique. Pour un dictionnaire, `d.get("cle")`
reste le plus simple.

## 12. `with` et gestionnaires de contexte

Le mot-clé `with` garantit la libération de la ressource, même en cas d'erreur.

```python
# Exemple : with et gestionnaires de contexte.
with open("fichier.txt", "w", encoding="utf-8") as f:
    f.write("bonjour")
```

Équivalent manuel avec `try` / `finally`, mais plus court et plus sûr.

Un objet est un context manager s'il implémente `__enter__` et
`__exit__`.

```python
# Exemple : with et gestionnaires de contexte.
class Ressource:
    def __enter__(self):
        print("ouverture")
        return self

    def __exit__(self, exc_type, exc, tb):
        print("fermeture")


with Ressource():
    print("utilisation")
```

**Sortie attendue**

```text
ouverture
utilisation
fermeture
```

## 13. Groupes d'exceptions (Python 3.11)

```python
# Exemple : Groupes d'exceptions (Python 3.11).
try:
    raise ExceptionGroup("erreurs", [ValueError("a"), TypeError("b")])
except* ValueError as e:
    print("valeur", e.exceptions)
except* TypeError as e:
    print("type", e.exceptions)
```

**Sortie attendue**

```text
valeur (ValueError('a'),)
type (TypeError('b'),)
```

`except*` traite plusieurs erreurs simultanément, chacune dans le bloc
correspondant à son type. Peu courant, mais utile pour les traitements
parallèles.

## 14. `assert`

`assert` vérifie une condition de développement :

```python
# Exemple : assert.
def moyenne(valeurs):
    assert valeurs, "la liste ne doit pas être vide"
    return sum(valeurs) / len(valeurs)
```

Les assertions sont désactivées avec `python -O`. Ne les utilisez pas pour
valider des entrées utilisateur : levez une exception explicite.

## 15. Journaliser plutôt qu'afficher

```python
# Exemple : Journaliser plutôt qu'afficher.
import logging

logging.basicConfig(level=logging.INFO)
try:
    int("abc")
except ValueError:
    logging.exception("conversion échouée")
```

`logging.exception` enregistre la trace complète. En production, préférez cela à
`print`.

## 16. Pièges

1. `except` nu masque les erreurs.
2. `except` trop large autour de beaucoup de code.
3. Oublier `raise` pour propager.
4. Utiliser les exceptions pour un flux normal.
5. Comparer les messages d'erreur au lieu du type.
6. Oublier `finally` ou `with` pour libérer une ressource.
7. Attraper `BaseException`.

## 17. Mise en pratique

```python
def saisir_entier(texte):
    # Redemande tant que l'utilisateur ne saisit pas un entier valide.
    while True:
        try:
            return int(input(texte))
        except ValueError:
            print("Entier attendu, réessayez.")
```

Cette boucle redemande tant que la saisie est invalide.

## Projet — le distributeur

Les erreurs métier sont explicites.

```python
class RenduImpossible(Exception):
    # Exception levée quand le stock de pièces ne permet pas le rendu.
    pass


def verifier_achat(credit, prix, rendu):
    # Vérifie le crédit puis la possibilité de rendre la monnaie.
    if credit < prix:
        raise ValueError("crédit insuffisant")
    if rendu is None:
        raise RenduImpossible("pas assez de pièces pour le rendu")
    return "achat accepté"


try:
    # Crédit insuffisant : on attrape ValueError.
    verifier_achat(100, 150, None)
except ValueError as erreur:
    print(erreur)
```

**Sortie attendue**

```text
crédit insuffisant
```

Une exception dédiée distingue un problème de rendu d'un problème de crédit.

## Points clés

- `try` / `except` traite les erreurs prévisibles.
- `else` s'exécute sans erreur ; `finally` toujours.
- `raise` lève une exception ; `raise ... from` chaîne les causes.
- Les exceptions personnalisées clarifient le domaine.
- N'attrapez que ce que vous savez traiter.
- `with` libère les ressources de façon fiable.
- Journalisez les erreurs inattendues.

## Exercices

1. Demander un entier jusqu'à obtenir une valeur valide.
2. Créer une exception `MontantInvalide` pour un paiement.
3. Lire un fichier absent et afficher un message clair.
4. Réécrire un `try` / `finally` avec `with`.
5. Distinguer `ValueError` et `TypeError` sur des conversions.
