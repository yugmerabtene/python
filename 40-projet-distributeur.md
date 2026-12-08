# Chapitre 40 — Projet : distributeur de snacks et de café

## Objectif

Construire une application en ligne de commande qui :

- affiche un catalogue ;
- accepte les pièces de 0,10 €, 0,20 €, 0,50 €, 1 € et 2 € ;
- encaisse un crédit et distribue un produit ;
- rend la monnaie avec les pièces disponibles ;
- enregistre le stock et les ventes dans des fichiers JSON.

Le code complet et commenté se trouve dans le dossier [`projet/`](projet/). Ce
chapitre explique les décisions et les points délicats.

## Deux versions

Le dossier contient deux programmes qui répondent au même cahier des charges :

| Fichier | Style | Données |
|---------|-------|---------|
| `distributeur_procedural.py` | fonctions et dictionnaires | en mémoire, perdues à la fermeture |
| `distributeur.py` | classes | fichiers JSON, conservées entre deux lancements |

La version procédurale est la plus directe : un dictionnaire `etat` regroupe le
catalogue, le stock de pièces, le crédit et les ventes ; des fonctions le
modifient. Elle ne contient ni classe ni `import json`.

La version JSON ajoute la persistance et range les opérations dans une classe
`Distributeur`. Les deux versions partagent la même fonction de calcul de rendu
et les mêmes règles d'achat.

## 1. Structure

```text
projet/
├── distributeur.py
├── distributeur_procedural.py
├── produits.json
├── etat.json
└── README.md
```

- `produits.json` : catalogue stable de la version JSON.
- `etat.json` : stock des pièces et historique de la version JSON.
- `distributeur.py` : logique et interface de la version JSON.
- `distributeur_procedural.py` : même logique avec des fonctions, sans JSON.

## 2. Les montants en centimes

Un prix de 1,50 € est stocké `150`. Les pièces valent `10`, `20`, `50`, `100`,
`200`.

Pourquoi éviter les flottants ? `0.1 + 0.2` ne vaut pas exactement `0.3`. Avec des
entiers, les additions et les comparaisons sont exactes.

```python
# Exemple : Les montants en centimes.
PIECES = (10, 20, 50, 100, 200)
```

## 3. Le catalogue

```json
[
  {"id": 1, "nom": "Café", "prix": 150, "stock": 5},
  {"id": 2, "nom": "Snack", "prix": 200, "stock": 4},
  {"id": 3, "nom": "Eau", "prix": 100, "stock": 6},
  {"id": 4, "nom": "Thé", "prix": 120, "stock": 3}
]
```

L'identifiant sert à sélectionner un produit. Le stock décrémente à chaque achat.

## 4. La classe `Produit`

```python
# Exemple : La classe Produit.
class Produit:
    def __init__(self, identifiant, nom, prix, stock):
        self.identifiant = identifiant
        self.nom = nom
        self.prix = prix
        self.stock = stock

    @classmethod
    def depuis_dict(cls, data):
        return cls(data["id"], data["nom"], data["prix"], data["stock"])

    def vers_dict(self):
        return {
            "id": self.identifiant,
            "nom": self.nom,
            "prix": self.prix,
            "stock": self.stock,
        }

    @property
    def disponible(self):
        return self.stock > 0
```

Les méthodes `depuis_dict` et `vers_dict` font le lien avec JSON. La propriété
`disponible` évite de répéter `stock > 0` partout.

## 5. Rendre la monnaie

C'est la partie la plus intéressante. Une stratégie gloutonne (prendre la plus
grosse pièce possible) peut échouer quand les pièces sont limitées.

Exemple : rendre 0,60 € avec une pièce de 0,50 € et trois pièces de 0,20 €. Le
glouton prend 0,50 €, puis il ne peut pas faire 0,10 €. La bonne solution est
trois pièces de 0,20 €.

Le projet utilise une programmation dynamique bornée :

```python
# Exemple : Rendre la monnaie.
def calculer_rendu(montant, stock_pieces):
    if montant < 0:
        raise ValueError("montant négatif")
    if montant == 0:
        return {}

    pieces = [p for p in PIECES if stock_pieces.get(p, 0) > 0]
    infini = float("inf")
    n = len(pieces)

    dp = [[infini] * (montant + 1) for _ in range(n + 1)]
    dp[0][0] = 0

    for i, piece in enumerate(pieces, start=1):
        maximum = stock_pieces[piece]
        for cible in range(montant + 1):
            meilleur = dp[i - 1][cible]
            limite = min(maximum, cible // piece)
            for nombre in range(1, limite + 1):
                precedent = dp[i - 1][cible - nombre * piece]
                if precedent + nombre < meilleur:
                    meilleur = precedent + nombre
            dp[i][cible] = meilleur

    if dp[n][montant] == infini:
        return None

    rendu = {}
    reste = montant
    for i in range(n, 0, -1):
        piece = pieces[i - 1]
        maximum = stock_pieces[piece]
        for nombre in range(min(maximum, reste // piece), -1, -1):
            if dp[i - 1][reste - nombre * piece] + nombre == dp[i][reste]:
                if nombre:
                    rendu[piece] = nombre
                reste -= nombre * piece
                break

    return dict(sorted(rendu.items(), reverse=True))
```

Lecture :

- `dp[i][a]` est le nombre minimal de pièces pour faire `a` avec les `i` premières
  coupures.
- On essaie `nombre` copies de la pièce courante, dans la limite du stock.
- Si la valeur finale est infinie, aucun rendu n'est possible.
- La reconstruction relit les choix depuis la fin.

Le résultat est un dictionnaire `{centimes: nombre}`.

## 6. La classe `Distributeur`

Elle regroupe l'état et les opérations. L'extrait ci-dessous vient de
`projet/distributeur.py` ; les constantes `CATALOGUE` et `ETAT` sont définies
plus haut dans ce fichier.

```python
# Exemple : La classe Distributeur.
class Distributeur:
    def __init__(self, catalogue=CATALOGUE, etat=ETAT):
        self.catalogue_path = Path(catalogue)
        self.etat_path = Path(etat)
        self.produits = []
        self.stock_pieces = {}
        self.ventes = []
        self.credit = 0
        self.pieces_inserees = {}
        self.charger()
```

### Chargement

```python
# Exemple : Chargement.
def charger(self):
    with self.catalogue_path.open(encoding="utf-8") as fichier:
        self.produits = [Produit.depuis_dict(p) for p in json.load(fichier)]

    if self.etat_path.exists():
        with self.etat_path.open(encoding="utf-8") as fichier:
            data = json.load(fichier)
    else:
        data = {}

    self.stock_pieces = {
        int(piece): int(nombre)
        for piece, nombre in data.get("stock_pieces", {}).items()
    }
    for piece in PIECES:
        self.stock_pieces.setdefault(piece, 0)
    self.ventes = data.get("ventes", [])
```

Les clés JSON sont des chaînes : `"10"` doit redevenir `10` pour les calculs.

### Insertion d'une pièce

```python
# Exemple : Insertion d'une pièce.
def inserer_piece(self, piece):
    if piece not in PIECES:
        raise ValueError("pièce non acceptée")
    self.pieces_inserees[piece] = self.pieces_inserees.get(piece, 0) + 1
    self.credit += piece
```

On garde le détail des pièces insérées pour pouvoir les réutiliser dans le rendu
et lors d'une annulation.

### Achat

```python
# Exemple : Achat.
def acheter(self, identifiant):
    produit = self.trouver_produit(identifiant)
    if produit is None:
        raise ValueError("produit inconnu")
    if not produit.disponible:
        raise ValueError("produit épuisé")
    if self.credit < produit.prix:
        manque = (produit.prix - self.credit) / 100
        raise ValueError(f"il manque {manque:.2f} €")

    montant_rendu = self.credit - produit.prix
    rendu = calculer_rendu(montant_rendu, self.stock_avec_insertion())
    if rendu is None:
        raise ValueError("rendu impossible avec les pièces disponibles")

    for piece, nombre in self.pieces_inserees.items():
        self.stock_pieces[piece] = self.stock_pieces.get(piece, 0) + nombre
    for piece, nombre in rendu.items():
        self.stock_pieces[piece] -= nombre

    produit.stock -= 1
    self.ventes.append({...})

    self.credit = 0
    self.pieces_inserees = {}
    self.sauvegarder()
    return produit, montant_rendu, rendu
```

Le rendu est calculé avec le stock **plus** les pièces insérées, car ces pièces
vont entrer dans la machine. Si le rendu échoue, rien n'est modifié.

### Annulation

```python
# Exemple : Annulation.
def annuler(self):
    if self.credit == 0:
        return {}
    rendu = calculer_rendu(self.credit, self.stock_avec_insertion())
    if rendu is None:
        raise RuntimeError("rendu impossible")
    ...
```

Comme les pièces insérées s'additionnent exactement au crédit, l'annulation peut
toujours rendre la somme.

## 7. Sauvegarde

```python
# Exemple : Sauvegarde.
def sauvegarder(self):
    with self.catalogue_path.open("w", encoding="utf-8") as fichier:
        json.dump(
            [p.vers_dict() for p in self.produits],
            fichier,
            ensure_ascii=False,
            indent=2,
        )
        fichier.write("\n")

    data = {
        "stock_pieces": {
            str(piece): nombre for piece, nombre in self.stock_pieces.items()
        },
        "ventes": self.ventes,
    }
    with self.etat_path.open("w", encoding="utf-8") as fichier:
        json.dump(data, fichier, ensure_ascii=False, indent=2)
        fichier.write("\n")
```

`ensure_ascii=False` conserve les accents. L'indentation rend le fichier lisible.

## 8. Le menu

```python
# Exemple : Le menu.
def main():
    distributeur = Distributeur()
    while True:
        print(f"Crédit : {distributeur.credit / 100:.2f} €")
        print("1. Afficher le catalogue")
        print("2. Insérer une pièce")
        print("3. Acheter un produit")
        print("4. Annuler et récupérer la monnaie")
        print("0. Quitter")
        choix = input("Votre choix : ").strip()
        ...
```

Les erreurs métier sont attrapées :

```python
# Exemple : Le menu.
try:
    ...
except (ValueError, RuntimeError) as erreur:
    print(f"Erreur : {erreur}")
```

Le programme redemande au lieu de s'arrêter.

## 9. Lancer le projet

### Version avec JSON

Dans VSCode, ouvrir le dossier `projet`, ouvrir `distributeur.py`, puis exécuter.
Dans un terminal :

```bash
cd projet
python3 distributeur.py
```

Sous Windows :

```bat
cd projet
python distributeur.py
```

### Version procédurale sans JSON

Ouvrir `distributeur_procedural.py` dans VSCode, ou lancer :

```bash
cd projet
python3 distributeur_procedural.py
```

Sous Windows :

```bat
cd projet
python distributeur_procedural.py
```

Les deux programmes affichent le même menu. La version procédurale ne lit et
n'écrit aucun fichier : le stock et les ventes sont perdus à la fermeture.

## 10. Scénarios de test

### Achat avec rendu

Entrées :

```text
2
200
3
1
0
```

Sortie attendue (extrait) :

```text
Crédit : 2.00 €
Produit distribué : Café
Rendu : 1 x 0.50 €
```

Le stock du café passe de 5 à 4, la machine gagne une pièce de 2 € et perd une
pièce de 0,50 €.

### Achat sans rendu

Insérer 1 €, acheter l'eau à 1 € : le rendu est vide.

### Rendu impossible

Si la machine n'a plus de pièces adaptées, l'achat est refusé. Le crédit reste
disponible ; l'utilisateur peut insérer une autre pièce ou annuler.

### Annulation

Insérer 1 € puis choisir `4` : la machine rend 1 € et le crédit revient à zéro.

### Quitter avec du crédit

Le programme rend automatiquement le crédit restant avant de quitter.

## 11. Points délicats

1. Ne jamais calculer de monnaie avec des flottants.
2. Ne pas utiliser un algorithme glouton avec un stock limité.
3. Mettre à jour le stock des pièces après le rendu, pas avant.
4. Sauvegarder seulement après une opération réussie.
5. Convertir les clés JSON en entiers.
6. Gérer les entrées invalides avec `try` / `except`.
7. Vérifier le stock du produit avant l'achat.

## 12. Version procédurale sans JSON

La version `distributeur_procedural.py` suit le même algorithme, mais elle
remplace les objets par un dictionnaire `etat` et des fonctions. `creer_etat`
regroupe le catalogue, le stock de pièces, les ventes, le crédit et les pièces
insérées. `inserer_piece`, `acheter` et `annuler` prennent ce dictionnaire en
paramètre et le modifient.

Les fonctions `calculer_rendu`, `formater_pieces` et `demander_entier` sont
identiques dans les deux versions. Seule l'organisation change : dictionnaire
d'état et fonctions d'un côté, classe `Distributeur` de l'autre.

Cette version ne sauvegarde rien. Elle est utile pour comprendre le rôle des
fonctions et des structures de données avant d'ajouter la persistance.

## 13. Extensions

- Réapprovisionnement protégé par un mot de passe.
- Rapport des ventes par produit.
- Export CSV de l'historique.
- Tests automatiques de `calculer_rendu`.
- Interface graphique avec Tkinter.
- API HTTP avec FastAPI et base MongoDB.

Le [cours FastAPI](https://github.com/yugmerabtene/fastApi) reprend la suite avec
un autre projet : une API de tâches, puis MongoDB.

## Ce qu'il faut retenir

- Un projet complet combine structures de données, fonctions, classes, fichiers
  et validation.
- Le même projet peut être écrit en procédural sans JSON, ou en objets avec
  persistance JSON.
- Les entiers en centimes évitent les erreurs d'arrondi.
- Le rendu de monnaie avec stock limité demande un algorithme, pas une simple
  boucle gloutonne.
- La persistance JSON suffit pour un usage local.
- Des tests manuels et automatiques sécurisent les opérations critiques.
