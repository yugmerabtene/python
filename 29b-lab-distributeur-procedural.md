# Lab — Distributeur procédural

Ce lab se fait juste avant le cours sur les classes. Il reprend les fonctions,
les dictionnaires, les boucles et les exceptions dans un programme complet.
Vous allez construire un distributeur de snacks et de café en deux itérations.

La correction se trouve dans :

- `projets/procedural/iteration-01/distributeur.py`
- `projets/procedural/iteration-02/distributeur.py`

Ne lisez la correction qu'après avoir essayé l'itération correspondante.

## Règles communes

- La machine accepte les pièces de 0,10 €, 0,20 €, 0,50 €, 1 € et 2 €.
- Les montants sont stockés en centimes : `150` pour 1,50 €.
- Le catalogue contient au moins quatre produits avec un `id`, un `nom`, un
  `prix` en centimes et un `stock`.
- L'utilisateur insère des pièces, puis choisit un produit.
- La machine rend la monnaie avec les pièces réellement disponibles.
- Si le rendu est impossible, l'achat est refusé et le crédit reste disponible.
- Un achat ne modifie le stock et l'historique que si le rendu est possible.
- Le programme ne doit pas planter sur une saisie invalide.

## Itération 1 — sans persistance

### Objectif

Écrire un programme procédural complet dont toutes les données restent en
mémoire. Le programme repart de zéro à chaque lancement.

### Organisation attendue

Utiliser un dictionnaire `etat` avec les clés suivantes :

```python
etat = {
    "produits": [...],
    "stock_pieces": {10: 20, 20: 20, 50: 10, 100: 10, 200: 5},
    "ventes": [],
    "credit": 0,
    "pieces_inserees": {},
}
```

`pieces_inserees` contient les pièces de la transaction en cours. Le stock de la
machine ne doit être modifié qu'au moment de l'achat ou de l'annulation.

Écrire au minimum les fonctions suivantes :

| Fonction | Rôle |
|----------|------|
| `creer_catalogue()` | renvoie la liste initiale des produits |
| `creer_stock_pieces()` | renvoie le stock initial des coupures |
| `formater_pieces(pieces)` | transforme `{50: 1}` en `1 x 0,50 €` |
| `calculer_rendu(montant, stock)` | renvoie un dictionnaire de pièces ou `None` |
| `afficher_catalogue(etat)` | affiche les produits et leur disponibilité |
| `afficher_pieces(etat)` | affiche les coupures acceptées et le stock |
| `trouver_produit(etat, identifiant)` | renvoie un produit ou `None` |
| `inserer_piece(etat, piece)` | ajoute une pièce au crédit |
| `acheter(etat, identifiant)` | effectue un achat et renvoie le rendu |
| `annuler(etat)` | rend le crédit en cours |
| `demander_entier(prompt)` | redemande tant que la saisie n'est pas un entier |
| `main()` | affiche le menu et appelle les fonctions |

### Menu

```text
1. Afficher le catalogue
2. Insérer une pièce
3. Acheter un produit
4. Annuler et récupérer la monnaie
0. Quitter
```

### Calcul du rendu

La fonction `calculer_rendu` doit respecter le stock de chaque coupure et
minimiser le nombre de pièces rendues. Une solution par programmation dynamique
est attendue :

- `dp[i][cible]` contient le nombre minimal de pièces pour atteindre `cible` en
  utilisant les `i` premiers types de pièces ;
- on ne peut utiliser une coupure qu'un nombre limité de fois, selon le stock ;
- si aucune combinaison n'est possible, la fonction renvoie `None`.

Exemple à vérifier : avec une seule pièce de 0,50 € et trois pièces de 0,20 €,
rendre 0,60 € doit utiliser trois pièces de 0,20 €. La pièce de 0,50 € ne permet
pas de compléter 0,10 €.

### Tests manuels

1. Insérer 2 €, acheter un café à 1,50 € : le rendu est 0,50 €.
2. Insérer 1 €, acheter un snack à 2 € : message « il manque 1,00 € ».
3. Insérer 0,10 €, acheter un café : le crédit reste à 0,10 €.
4. Insérer 2 €, puis annuler : le rendu est 2 € et le crédit revient à 0.
5. Quitter avec du crédit : le programme rend la monnaie avant de sortir.
6. Saisir `abc` au menu : le programme redemande un entier sans planter.

### Contraintes

- Pas de classe dans cette itération.
- Pas de fichier, pas de `json`, pas de `global`.
- Les montants restent des entiers en centimes.
- Chaque fonction doit avoir une responsabilité claire.

## Itération 2 — avec persistance JSON

### Objectif

Ajouter la persistance sans changer l'organisation procédurale. Le programme
doit retrouver le stock et les ventes après un redémarrage.

### Fichiers

Créer deux fichiers dans le dossier de l'itération :

- `produits.json` : catalogue et stock des produits ;
- `etat.json` : stock des pièces et historique des ventes.

Exemple de `produits.json` :

```json
[
  { "id": 1, "nom": "Café", "prix": 150, "stock": 5 },
  { "id": 2, "nom": "Snack", "prix": 200, "stock": 4 },
  { "id": 3, "nom": "Eau", "prix": 100, "stock": 6 },
  { "id": 4, "nom": "Thé", "prix": 120, "stock": 3 }
]
```

Exemple d'`etat.json` :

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

### Nouvelles fonctions

| Fonction | Rôle |
|----------|------|
| `charger_etat()` | lit les deux fichiers et reconstruit le dictionnaire `etat` |
| `sauvegarder_etat(etat)` | écrit le catalogue et l'état courant |

Ajouter aussi deux constantes construites avec `Path(__file__).resolve().parent`,
pour que le programme retrouve ses fichiers même s'il est lancé depuis un autre
dossier :

```python
DOSSIER = Path(__file__).resolve().parent
CATALOGUE = DOSSIER / "produits.json"
ETAT = DOSSIER / "etat.json"
```

### Règles de persistance

- `charger_etat()` lit `produits.json` et `etat.json`.
- Les clés JSON sont des chaînes : convertir les coupures en entiers.
- Si une coupure manque dans `etat.json`, la créer avec un stock nul.
- `sauvegarder_etat()` est appelée après un achat réussi et après une annulation.
- Le crédit et les pièces insérées ne sont pas sauvegardés : ils appartiennent à
  la transaction en cours.
- Les ventes sont ajoutées à `etat["ventes"]` avec le produit, le prix, le
  montant inséré, le rendu et le détail du rendu.

### Tests manuels

1. Acheter un café, quitter, relancer : le stock du café a diminué et la vente
   est toujours dans `etat.json`.
2. Annuler un crédit, quitter, relancer : le stock des pièces a été mis à jour.
3. Modifier le stock d'un produit dans `produits.json`, relancer : le catalogue
   affiche la nouvelle valeur.
4. Supprimer `etat.json`, relancer : le programme recrée un état initial.
5. Vérifier que `etat.json` reste lisible par un humain : indentation de 2
   espaces, accents conservés avec `ensure_ascii=False`.

## Correction

Après avoir testé votre version, comparer avec :

- `projets/procedural/iteration-01/distributeur.py` pour l'itération 1 ;
- `projets/procedural/iteration-02/distributeur.py` pour l'itération 2.

Points à vérifier dans la correction :

- le calcul du rendu se fait avant toute modification du stock ;
- `stock_avec_insertion()` simule l'ajout des pièces de la transaction ;
- `acheter()` et `annuler()` sauvegardent l'état seulement après une opération
  réussie ;
- le menu attrape `ValueError` et `RuntimeError` pour afficher un message clair ;
- le programme rend le crédit restant lorsqu'on quitte avec `0`.
