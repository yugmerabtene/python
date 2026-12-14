# Chapitre 22 — JSON

## Objectifs

- Convertir des objets Python en JSON et inversement.
- Lire et écrire des fichiers JSON.
- Contrôler l'indentation et les caractères Unicode.
- Serialize des types non pris en charge.

---

## 1. Qu'est-ce que JSON ?

JSON (JavaScript Object Notation) est un format texte d'échange de données. Il
est lisible par un humain et par la plupart des langages.

```json
{
  "nom": "Café",
  "prix": 1.5,
  "stock": 10,
  "disponible": true
}
```

Le module standard s'appelle `json`.

## 2. `dumps` : Python vers JSON

```python
# Exemple : dumps : Python vers JSON.
import json

data = {"nom": "Café", "prix": 1.5, "stock": 10, "disponible": True}
texte = json.dumps(data)

print(texte)
```

**Sortie attendue**

```text
{"nom": "Caf\u00e9", "prix": 1.5, "stock": 10, "disponible": true}
```

Par défaut, les caractères non ASCII sont échappés. Pour les conserver :

```python
# Exemple : dumps : Python vers JSON.
print(json.dumps(data, ensure_ascii=False))
```

**Sortie attendue**

```text
{"nom": "Café", "prix": 1.5, "stock": 10, "disponible": true}
```

## 3. Indentation et tri

```python
# Exemple : Indentation et tri.
import json

data = {"b": 2, "a": 1}
print(json.dumps(data, indent=2, sort_keys=True))
```

**Sortie attendue**

```text
{
  "a": 1,
  "b": 2
}
```

`indent` produit un JSON lisible ; `sort_keys` trie les clés. Pour un échange
compact, utilisez `separators` :

```python
# Exemple : Indentation et tri.
print(json.dumps(data, separators=(",", ":")))
```

**Sortie attendue**

```text
{"b":2,"a":1}
```

## 4. `loads` : JSON vers Python

```python
# Exemple : loads : JSON vers Python.
import json

texte = '{"nom": "Café", "prix": 1.5, "stock": 10}'
data = json.loads(texte)

print(data)
print(type(data))
print(data["nom"])
```

**Sortie attendue**

```text
{'nom': 'Café', 'prix': 1.5, 'stock': 10}
<class 'dict'>
Café
```

Correspondance des types :

| JSON | Python |
|------|--------|
| objet | `dict` |
| tableau | `list` |
| chaîne | `str` |
| nombre entier | `int` |
| nombre décimal | `float` |
| `true` / `false` | `True` / `False` |
| `null` | `None` |

Un JSON invalide lève `json.JSONDecodeError`.

## 5. Fichiers JSON

Écrire :

```python
# Exemple : Fichiers JSON.
import json

data = {"nom": "Café", "prix": 1.5}

with open("produits.json", "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=2)
```

Lire :

```python
# Exemple : Fichiers JSON.
import json

with open("produits.json", encoding="utf-8") as f:
    data = json.load(f)

print(data["nom"])
```

**Sortie attendue**

```text
Café
```

- `dump` écrit dans un fichier.
- `load` lit depuis un fichier.
- `dumps` / `loads` travaillent sur des chaînes.

## 6. Types non serializable

Un `set`, un `datetime` ou un objet personnalisé ne sont pas serializable
directement.

```python
# Exemple : Types non serializable.
import json

json.dumps({"tags": {"a", "b"}})
```

```text
TypeError: Object of type set is not JSON serializable
```

Solutions : convertir avant.

```python
# Exemple : Types non serializable.
import json

data = {"tags": sorted({"a", "b"})}
print(json.dumps(data))
```

**Sortie attendue**

```text
{"tags": ["a", "b"]}
```

Pour les dates, fournissez une fonction `default` :

```python
# Exemple : Types non serializable.
import json
from datetime import datetime

def encoder(obj):
    if isinstance(obj, datetime):
        return obj.isoformat()
    raise TypeError(f"Type non serializable : {type(obj).__name__}")

print(json.dumps({"date": datetime(2026, 1, 15, 10, 30)}, default=encoder))
```

**Sortie attendue**

```text
{"date": "2026-01-15T10:30:00"}
```

## 7. Transformer à la lecture

`object_hook` permet de convertir les objets JSON en objets Python adaptés :

```python
# Exemple : Transformer à la lecture.
import json
from datetime import datetime

def decoder(d):
    if "date" in d:
        d["date"] = datetime.fromisoformat(d["date"])
    return d

data = json.loads('{"date": "2026-01-15T10:30:00"}', object_hook=decoder)
print(type(data["date"]))
```

**Sortie attendue**

```text
<class 'datetime.datetime'>
```

## 8. Nombres spéciaux

Par défaut, `NaN` et `Infinity` sont écrits sans guillemets, ce qui n'est pas du
JSON strict :

```python
# Exemple : Nombres spéciaux.
import json
import math

print(json.dumps({"x": math.inf}))
```

**Sortie attendue**

```text
{"x": Infinity}
```

Pour interdire ces valeurs :

```python
# Exemple : Nombres spéciaux.
print(json.dumps({"x": math.inf}, allow_nan=False))
```

```text
ValueError: Out of range float values are not JSON compliant: inf
```

## 9. Sécurité

Ne faites jamais de deserialization de JSON avec `eval()` ou `exec()`.

```python
# À ne jamais faire
# data = eval(texte)
```

Utilisez `json.loads()`, qui n'exécute pas de code.

Ne faites pas confiance à un JSON externe pour la structure : validez les clés et
les types avant usage.

## 10. JSON comme stockage simple

JSON peut servir de « base de données » pour de petits volumes :

```python
# Exemple : JSON comme stockage simple.
import json
from pathlib import Path

FICHIER = Path("produits.json")

def charger():
    if not FICHIER.exists():
        return []
    with FICHIER.open(encoding="utf-8") as f:
        return json.load(f)

def sauvegarder(produits):
    with FICHIER.open("w", encoding="utf-8") as f:
        json.dump(produits, f, ensure_ascii=False, indent=2)
```

Limites : pas d'accès concurrent, pas de requêtes, pas de transactions, réécriture
complète du fichier. Pour plusieurs utilisateurs, passez à une vraie base de
données (MongoDB dans le cours FastAPI).

## 11. Pièges

1. JSON utilise `true`, `false`, `null` (pas `True`, `False`, `None`).
2. Les clés d'objet JSON sont toujours des chaînes.
3. Les tuples deviennent des listes après un aller-retour.
4. Les ensembles ne sont pas serializable.
5. `NaN` et `Infinity` ne sont pas du JSON strict.
6. Un JSON invalide lève `JSONDecodeError`.
7. N'utilisez jamais `eval()` pour lire du JSON.

## 12. Mise en pratique

1. Créer un dictionnaire représentant un produit.
2. L'écrire dans `produit.json` avec une indentation de 2.
3. Le relire et afficher le nom.
4. Ajouter un champ `date_ajout` au format ISO.

## Projet — le distributeur

Le projet sépare deux fichiers JSON. `produits.json` contient une liste de
produits ; `etat.json` contient le stock des pièces et les ventes. Depuis la
racine du cours, le catalogue de la version orientée objet se trouve dans
`projets/poo/iteration-02/produits.json` :

```python
import json
from pathlib import Path

# Ouvre le catalogue du projet en lecture.
with Path("projets/poo/iteration-02/produits.json").open(encoding="utf-8") as fichier:
    produits = json.load(fichier)

# Nombre de produits et nom du premier.
print(len(produits))
print(produits[0]["nom"])
```

**Sortie attendue**

```text
4
Café
```

Les clés du stock de pièces sont des chaînes dans le fichier : `"50"` doit être
converti en entier avant les calculs.

## Points clés

- `dumps` / `loads` travaillent sur des chaînes.
- `dump` / `load` travaillent sur des fichiers.
- `ensure_ascii=False` conserve les accents.
- `indent` et `sort_keys` améliorent la lisibilité.
- Les types non natifs nécessitent `default` ou une conversion.
- JSON est un format de données, pas de code.

## Exercices

1. Convertir une liste de produits en JSON puis la relire.
2. Écrire un fichier JSON lisible avec des accents.
3. Serialize un objet contenant une date.
4. Provoquer puis corriger une `TypeError` avec un `set`.
5. Écrire deux fonctions `charger` / `sauvegarder` pour un fichier JSON.
