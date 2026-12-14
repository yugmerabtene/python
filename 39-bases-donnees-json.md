# Chapitre 39 — Une base de données avec JSON

## Objectifs

- Concevoir un schéma de données simple.
- Charger, valider, modifier et sauvegarder un fichier JSON.
- Écrire de façon atomique pour éviter la corruption.
- Reconnaître les limites de JSON comme base de données.

---

## 1. Pourquoi JSON ?

Pour un petit programme local, un fichier JSON suffit :

- pas de serveur à installer ;
- lisible et modifiable à la main ;
- sauvegarde triviale ;
- parfait pour le projet distributeur.

Ce n'est pas une vraie base de données : pas de requêtes, pas de transactions, pas
d'accès concurrent fiable.

## 2. Séparer catalogue et état

Le projet utilise deux fichiers aux rôles distincts.

`produits.json` décrit le catalogue :

```json
[
  {"id": 1, "nom": "Café", "prix": 150, "stock": 5},
  {"id": 2, "nom": "Snack", "prix": 200, "stock": 4},
  {"id": 3, "nom": "Eau", "prix": 100, "stock": 6},
  {"id": 4, "nom": "Thé", "prix": 120, "stock": 3}
]
```

`etat.json` contient l'état variable de la machine :

```json
{
  "stock_pieces": {
    "10": 20,
    "20": 20,
    "50": 10,
    "100": 10,
    "200": 5
  },
  "ventes": []
}
```

Séparer les deux évite d'écraser le catalogue quand on enregistre une vente.

## 3. Charger avec des valeurs par défaut

```python
# Exemple : Charger avec des valeurs par défaut.
import json
from pathlib import Path

def charger_etat(chemin):
    chemin = Path(chemin)
    if not chemin.exists():
        return {"stock_pieces": {}, "ventes": []}
    with chemin.open(encoding="utf-8") as fichier:
        data = json.load(fichier)
    data.setdefault("stock_pieces", {})
    data.setdefault("ventes", [])
    return data
```

`setdefault` garantit que les clés attendues existent, même si le fichier a été
modifié à la main.

## 4. Sauvegarder de façon atomique

Une écriture directe peut laisser un fichier incomplet si le programme s'arrête.
On écrit dans un fichier temporaire puis on remplace :

```python
# Exemple : Sauvegarder de façon atomique.
import os
import json
from pathlib import Path

def sauvegarder_json(chemin, data):
    chemin = Path(chemin)
    temporaire = chemin.with_suffix(chemin.suffix + ".tmp")
    with temporaire.open("w", encoding="utf-8") as fichier:
        json.dump(data, fichier, ensure_ascii=False, indent=2)
        fichier.write("\n")
        fichier.flush()
        os.fsync(fichier.fileno())
    os.replace(temporaire, chemin)
```

`os.replace` remplace le fichier de façon atomique sur le même système de
fichiers.

## 5. Une petite couche de stockage

```python
# Exemple : Une petite couche de stockage.
class StockJSON:
    def __init__(self, chemin):
        self.chemin = Path(chemin)
        self.data = self.charger()

    def charger(self):
        if not self.chemin.exists():
            self.format_liste = True
            return {"produits": []}
        with self.chemin.open(encoding="utf-8") as fichier:
            data = json.load(fichier)
        if isinstance(data, list):
            self.format_liste = True
            return {"produits": data}
        if not isinstance(data, dict):
            raise ValueError("format JSON invalide")
        self.format_liste = False
        data.setdefault("produits", [])
        return data

    def sauvegarder(self):
        if self.format_liste:
            sauvegarder_json(self.chemin, self.data["produits"])
        else:
            sauvegarder_json(self.chemin, self.data)

    def produits(self):
        return list(self.data["produits"])

    def trouver(self, identifiant):
        for produit in self.data["produits"]:
            if produit["id"] == identifiant:
                return produit
        return None

    def ajouter(self, produit):
        if self.trouver(produit["id"]) is not None:
            raise ValueError("identifiant déjà utilisé")
        self.data["produits"].append(produit)
        self.sauvegarder()

    def supprimer(self, identifiant):
        produit = self.trouver(identifiant)
        if produit is None:
            raise ValueError("produit inconnu")
        self.data["produits"].remove(produit)
        self.sauvegarder()

    def modifier_stock(self, identifiant, delta):
        produit = self.trouver(identifiant)
        if produit is None:
            raise ValueError("produit inconnu")
        nouveau = produit["stock"] + delta
        if nouveau < 0:
            raise ValueError("stock négatif")
        produit["stock"] = nouveau
        self.sauvegarder()
        return nouveau
```

Cette classe centralise les accès. Elle accepte le format racine liste de
`produits.json` ou un objet contenant une clé `produits`, et conserve ce format
lors de la sauvegarde. Le reste du programme ne manipule plus le JSON
directement.

## 6. Utilisation

```python
# Exemple : Utilisation.
from pathlib import Path

demo = Path("demo_produits.json")
demo.unlink(missing_ok=True)

stock = StockJSON(demo)
stock.ajouter({"id": 1, "nom": "Café", "prix": 150, "stock": 5})
stock.ajouter({"id": 2, "nom": "Thé", "prix": 120, "stock": 3})
print(stock.modifier_stock(1, -1))
print(stock.trouver(2)["nom"])
```

**Sortie attendue**

```text
4
Thé
```

Le fichier `demo_produits.json` contient alors les deux produits avec le stock mis
à jour.

## 7. Valider avant d'écrire

Un fichier JSON valide peut contenir des données incohérentes. Validez les
champs :

```python
# Exemple : Valider avant d'écrire.
def valider_produit(produit):
    champs = {"id", "nom", "prix", "stock"}
    if set(produit) != champs:
        raise ValueError("champs invalides")
    if type(produit["id"]) is not int or produit["id"] <= 0:
        raise ValueError("id invalide")
    if not isinstance(produit["nom"], str) or not produit["nom"].strip():
        raise ValueError("nom invalide")
    if type(produit["prix"]) is not int or produit["prix"] < 0:
        raise ValueError("prix invalide")
    if type(produit["stock"]) is not int or produit["stock"] < 0:
        raise ValueError("stock invalide")
```

Appelez cette fonction avant `ajouter` ou `modifier`.

## 8. Identifiants

Pour un identifiant auto-incrémenté :

```python
# Exemple : Identifiants.
def prochain_id(produits):
    if not produits:
        return 1
    return max(p["id"] for p in produits) + 1
```

Évitez de réutiliser un identifiant supprimé si des ventes y font référence.

## 9. Concurrence

Deux programmes qui écrivent le même fichier peuvent perdre des données.

- Un seul processus doit écrire à la fois.
- Le remplacement atomique évite les fichiers à moitié écrits, pas les conflits
  de mise à jour.
- Pour plusieurs utilisateurs, passez à SQLite, PostgreSQL ou MongoDB.

## 10. Limites de JSON

| Besoin | JSON seul |
|--------|-----------|
| Requêtes complexes | non |
| Transactions | non |
| Accès concurrent | risqué |
| Gros volumes | lent |
| Index | non |
| Types de dates | à convertir |

JSON convient tant que le volume reste petit et l'usage local.

## 11. Le modèle du projet

- `Produit` : `id`, `nom`, `prix` en centimes, `stock`.
- `stock_pieces` : dictionnaire `{centimes: nombre}`.
- `ventes` : liste d'objets avec produit, montant inséré, rendu.

Les clés JSON sont toujours des chaînes : `"50"` devient `50` après conversion
avec `int(piece)`.

## 12. Migration vers une vraie base

Le passage à MongoDB (cours FastAPI) reprend les mêmes idées :

- un document par produit ;
- une collection pour les ventes ;
- des requêtes côté base au lieu de parcourir une liste ;
- des écritures gérées par le serveur.

## Points clés

- JSON suffit pour un petit stockage local.
- Séparez les données stables du catalogue et l'état variable.
- Validez les données avant de les écrire.
- Sauvegardez de façon atomique.
- Centralisez les accès dans une classe.
- Passez à une vraie base pour le multi-utilisateur ou les gros volumes.

## Exercices

1. Ajouter une méthode `lister_disponibles` à `StockJSON`.
2. Écrire `valider_produit` et l'appeler dans `ajouter`.
3. Ajouter une méthode `augmenter_stock` avec un delta positif.
4. Calculer le prochain identifiant libre.
5. Provoquer un fichier JSON invalide et afficher un message clair.
