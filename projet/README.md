# Projet — Distributeur de snacks et de café

Ce projet conclut le cours Python. Il rassemble les notions vues dans les
chapitres : variables, dictionnaires, boucles, fonctions, exceptions, classes,
fichiers et JSON. Le fichier `distributeur.py` est commenté pour expliquer le
calcul de rendu, la gestion du stock et le cycle d'un achat.

## Règles de fonctionnement

- La machine accepte les pièces de 0,10 €, 0,20 €, 0,50 €, 1 € et 2 €.
- Les prix sont stockés en centimes (`150` pour 1,50 €) afin d'éviter les erreurs
  d'arrondi des nombres flottants.
- L'utilisateur insère des pièces, puis choisit un produit.
- La machine rend la monnaie avec les pièces réellement disponibles.
- Si le rendu est impossible, l'achat est refusé et le crédit est conservé.
- Le stock des produits et des pièces est enregistré dans `etat.json`.
- Chaque vente est ajoutée à l'historique.

## Fichiers

| Fichier | Rôle |
|---------|------|
| `distributeur.py` | programme principal |
| `produits.json` | catalogue des produits |
| `etat.json` | stock des pièces et historique des ventes |

## Lancer le programme

### Dans VSCode

1. Ouvrir le dossier `projet`.
2. Ouvrir `distributeur.py`.
3. Vérifier l'interpréteur avec `Python: Select Interpreter`.
4. Cliquer sur le bouton d'exécution ou utiliser `Ctrl+F5`.
5. Le terminal intégré affiche le menu.

### Dans un terminal

```bash
cd projet
python3 distributeur.py
```

Sous Windows :

```bat
cd projet
python distributeur.py
```

## Utilisation

```text
1. Afficher le catalogue
2. Insérer une pièce
3. Acheter un produit
4. Annuler et récupérer la monnaie
0. Quitter
```

Exemple : insérer 2 €, acheter un café à 1,50 €, la machine rend 0,50 €.

## Réinitialiser les données

Pour repartir d'un état propre, remplacez `etat.json` par :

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

Le catalogue se modifie directement dans `produits.json`. Chaque produit possède
un `id`, un `nom`, un `prix` en centimes et un `stock`.

## Vérifier le rendu de monnaie

La fonction `calculer_rendu` respecte le stock de chaque coupure et minimise le
nombre de pièces. Par exemple, avec une seule pièce de 0,50 € et trois pièces de
0,20 €, rendre 0,60 € doit utiliser trois pièces de 0,20 €, car la pièce de
0,50 € ne permet pas de compléter 0,10 €.

## Pistes d'extension

- Ajouter un mot de passe administrateur pour réapprovisionner.
- Générer un rapport des ventes à partir de `ventes`.
- Trier le catalogue par prix ou par stock.
- Écrire des tests automatiques des fonctions.
- Migrer le stockage vers une vraie base de données, comme MongoDB dans le cours
  FastAPI.

## Lien avec le cours FastAPI

Le cours Python s'arrête à un stockage JSON local. Le
[cours FastAPI](https://github.com/yugmerabtene/fastApi) reprend les mêmes
principes (données structurées, validation, persistance) avec une API HTTP,
Swagger et MongoDB, sur un projet différent.
