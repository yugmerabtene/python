# Chapitre 40 — Lab : distributeur orienté objet

## Objectif

Construire une application en ligne de commande qui :

- affiche un catalogue ;
- accepte les pièces de 0,10 €, 0,20 €, 0,50 €, 1 € et 2 € ;
- encaisse un crédit et distribue un produit ;
- rend la monnaie avec les pièces disponibles ;
- enregistre le stock et les ventes dans des fichiers JSON.

Ce chapitre contient l'énoncé du lab orienté objet, puis une correction
commentée. La correction complète se trouve dans :

- `projets/poo/iteration-01/distributeur.py` pour la version sans persistance ;
- `projets/poo/iteration-02/distributeur.py` pour la version avec JSON.

Le lab procédural correspondant se trouve dans
[`29b-lab-distributeur-procedural.md`](29b-lab-distributeur-procedural.md). Il se
fait avant le cours sur les classes.

## Énoncé du lab

### Itération 1 — orienté objet sans persistance

Écrire un programme complet avec des classes, mais sans fichier. Toutes les
données restent en mémoire et repartent de zéro à chaque lancement.

Créer une classe `Produit` avec :

- `identifiant`, `nom`, `prix` en centimes et `stock` ;
- une propriété `disponible` qui vaut `True` si le stock est supérieur à zéro ;
- une méthode `__str__` qui affiche une ligne lisible du catalogue.

Créer une classe `Distributeur` qui contient :

- `produits` : la liste des objets `Produit` ;
- `stock_pieces` : un dictionnaire `{centimes: nombre}` ;
- `ventes` : l'historique des achats ;
- `credit` : la somme insérée dans la transaction en cours ;
- `pieces_inserees` : le détail des pièces de la transaction en cours.

La classe doit fournir au minimum :

| Méthode | Rôle |
|---------|------|
| `afficher_catalogue()` | affiche les produits et leur disponibilité |
| `afficher_pieces()` | affiche les coupures acceptées et le stock |
| `trouver_produit(identifiant)` | renvoie un produit ou `None` |
| `inserer_piece(piece)` | ajoute une pièce au crédit |
| `stock_avec_insertion()` | simule le stock avec les pièces déjà insérées |
| `acheter(identifiant)` | effectue un achat et renvoie le rendu |
| `annuler()` | rend le crédit en cours |

Ajouter aussi les fonctions `formater_pieces`, `calculer_rendu`,
`demander_entier` et `main`. Le menu est le même que dans le lab procédural :

```text
1. Afficher le catalogue
2. Insérer une pièce
3. Acheter un produit
4. Annuler et récupérer la monnaie
0. Quitter
```

Contraintes :

- les montants restent des entiers en centimes ;
- le calcul du rendu se fait avant toute modification du stock ;
- un achat refusé ne modifie ni le stock ni l'historique ;
- le programme ne doit pas planter sur une saisie invalide ;
- aucun `import json`, aucun fichier dans cette itération.

### Itération 2 — orienté objet avec persistance JSON

Ajouter la persistance sans changer l'interface. La machine doit retrouver le
stock et les ventes après un redémarrage.

Créer deux fichiers dans le dossier de l'itération :

- `produits.json` : catalogue et stock des produits ;
- `etat.json` : stock des pièces et historique des ventes.

Ajouter à `Produit` :

- `depuis_dict(data)` : construit un produit depuis un dictionnaire JSON ;
- `vers_dict()` : transforme le produit en dictionnaire pour JSON.

Ajouter à `Distributeur` :

- un constructeur qui reçoit les chemins `catalogue` et `etat` ;
- `charger()` : lit les deux fichiers et reconstruit l'état ;
- `sauvegarder()` : écrit le catalogue et l'état courant.

Construire les chemins avec `Path(__file__).resolve().parent`, pour que le
programme retrouve ses fichiers même s'il est lancé depuis un autre dossier :

```python
from pathlib import Path

DOSSIER = Path(__file__).resolve().parent
CATALOGUE = DOSSIER / "produits.json"
ETAT = DOSSIER / "etat.json"
```

Règles de persistance :

- les clés JSON sont des chaînes : convertir les coupures en entiers ;
- si une coupure manque dans `etat.json`, la créer avec un stock nul ;
- `sauvegarder()` est appelée après un achat réussi et après une annulation ;
- le crédit et les pièces insérées ne sont pas sauvegardés ;
- les ventes sont ajoutées à l'historique avec le produit, le prix, le montant
  inséré, le rendu et le détail du rendu.

### Tests manuels

1. Insérer 2 €, acheter un café à 1,50 € : le rendu est 0,50 €.
2. Insérer 1 €, acheter un snack à 2 € : message « il manque 1,00 € ».
3. Insérer 2 €, puis annuler : le rendu est 2 € et le crédit revient à 0.
4. Quitter avec du crédit : le programme rend la monnaie avant de sortir.
5. Saisir `abc` au menu : le programme redemande un entier sans planter.
6. Itération 2 : acheter un café, quitter, relancer. Le stock a diminué et la
   vente est toujours dans `etat.json`.
7. Itération 2 : supprimer `etat.json`, relancer. Le programme recrée un état
   initial.

## Correction commentée

## 1. Organisation des corrections

```text
projets/
├── procedural/
│   ├── iteration-01/  procédural, données en mémoire
│   └── iteration-02/  procédural, persistance JSON
└── poo/
    ├── iteration-01/  orienté objet, données en mémoire
    └── iteration-02/  orienté objet, persistance JSON
```

Chaque dossier contient un `distributeur.py` autonome. Les itérations `02`
contiennent aussi `produits.json` et `etat.json`.

## 2. Les montants en centimes

Un prix de 1,50 € est stocké `150`. Les pièces valent `10`, `20`, `50`, `100`,
`200`.

Pourquoi éviter les flottants ? `0.1 + 0.2` ne vaut pas exactement `0.3`. Avec des
entiers, les additions et les comparaisons sont exactes.

```python
# Exemple : Les montants en centimes.
PIECES = (10, 20, 50, 100, 200)
STOCK_INITIAL = {10: 20, 20: 20, 50: 10, 100: 10, 200: 5}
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

Version de l'itération 1, sans JSON :

```python
# Exemple : La classe Produit.
class Produit:
    def __init__(self, identifiant, nom, prix, stock):
        self.identifiant = identifiant
        self.nom = nom
        self.prix = prix
        self.stock = stock

    @property
    def disponible(self):
        return self.stock > 0

    def __str__(self):
        etat = "disponible" if self.disponible else "épuisé"
        return (
            f"{self.identifiant}. {self.nom:<10} "
            f"{self.prix / 100:>5.2f} €  ({self.stock} en stock, {etat})"
        )
```

L'itération 2 ajoute les méthodes de conversion :

```python
# Exemple : Conversion entre objet et JSON.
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
```

La propriété `disponible` évite de répéter `stock > 0` partout.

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

### Itération 1 : sans fichier

Le constructeur crée directement le catalogue et le stock :

```python
# Exemple : Constructeur sans persistance.
class Distributeur:
    def __init__(self):
        self.produits = [
            Produit(1, "Café", 150, 5),
            Produit(2, "Snack", 200, 4),
            Produit(3, "Eau", 100, 6),
            Produit(4, "Thé", 120, 3),
        ]
        self.stock_pieces = {10: 20, 20: 20, 50: 10, 100: 10, 200: 5}
        self.ventes = []
        self.credit = 0
        self.pieces_inserees = {}
```

### Itération 2 : avec chargement

```python
from pathlib import Path

# Dans le projet, ces chemins sont construits avec Path(__file__).parent.
CATALOGUE = Path("produits.json")
ETAT = Path("etat.json")

# Exemple : Constructeur avec persistance.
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

        self.stock_pieces = {
            int(piece): int(nombre)
            for piece, nombre in data.get("stock_pieces", {}).items()
        }
        for piece in PIECES:
            self.stock_pieces.setdefault(piece, 0)
    else:
        data = {}
        self.stock_pieces = dict(STOCK_INITIAL)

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
        manque = produit.prix - self.credit
        raise ValueError(f"il manque {formater_montant(manque)} €")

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
vont entrer dans la machine. Si le rendu échoue, rien n'est modifié. Dans
l'itération 1, la ligne `self.sauvegarder()` n'existe pas.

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
toujours rendre la somme. L'itération 2 appelle `sauvegarder()` après avoir remis
le crédit à zéro.

## 7. Sauvegarde

```python
# Exemple : Sauvegarde.
def sauvegarder(self):
    sauvegarder_json(
        self.catalogue_path,
        [p.vers_dict() for p in self.produits],
    )
    sauvegarder_json(
        self.etat_path,
        {
            "stock_pieces": {
                str(piece): nombre
                for piece, nombre in self.stock_pieces.items()
            },
            "ventes": self.ventes,
        },
    )
```

`sauvegarder_json` est la fonction d'écriture atomique présentée au chapitre 39.
`ensure_ascii=False` conserve les accents et l'indentation rend le fichier
lisible.

## 8. Le menu

```python
# Exemple : Le menu.
def main():
    distributeur = Distributeur()
    while True:
        print(f"Crédit : {formater_montant(distributeur.credit)} €")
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
# Exemple : Gestion des erreurs.
try:
    ...
except (ValueError, RuntimeError) as erreur:
    print(f"Erreur : {erreur}")
```

Le programme redemande au lieu de s'arrêter.

## 9. Lancer le projet

### Version orientée objet avec JSON

```bash
python3 projets/poo/iteration-02/distributeur.py
```

Sous Windows :

```bat
python projets\poo\iteration-02\distributeur.py
```

### Version orientée objet sans JSON

```bash
python3 projets/poo/iteration-01/distributeur.py
```

Sous Windows :

```bat
python projets\poo\iteration-01\distributeur.py
```

Dans VSCode, ouvrir le `distributeur.py` de l'itération voulue, choisir
l'interpréteur avec `Python: Select Interpreter`, puis exécuter avec le bouton
d'exécution ou `Ctrl+F5`.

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
Crédit : 2,00 €
Produit distribué : Café
Rendu : 1 x 0,50 €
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

## 12. Lien avec le lab procédural

Le lab procédural construit le même programme avec un dictionnaire `etat` et des
fonctions, sans classe. Les deux versions partagent `calculer_rendu`,
`formater_pieces` et `demander_entier`.

Après le lab procédural, l'itération 1 de ce lab montre ce que les classes
apportent : les données et les opérations sont regroupées dans `Produit` et
`Distributeur`. L'itération 2 ajoute la persistance JSON.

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
- Le même projet peut être écrit en procédural ou en objet, avec ou sans
  persistance.
- Les entiers en centimes évitent les erreurs d'arrondi.
- Le rendu de monnaie avec stock limité demande un algorithme, pas une simple
  boucle gloutonne.
- La persistance JSON suffit pour un usage local.
- Des tests manuels et automatiques sécurisent les opérations critiques.
