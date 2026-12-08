# Projet — Distributeur de snacks et de café

Ce projet conclut le cours Python. Il existe en deux versions :

- `distributeur.py` : version avec base JSON, orientée objet, qui conserve le
  stock et les ventes entre deux lancements ;
- `distributeur_procedural.py` : version sans JSON, procédurale, qui garde
  toutes les données en mémoire et repart de zéro à chaque lancement.

Les deux fichiers sont commentés pour expliquer le calcul de rendu, la gestion
du stock et le cycle d'un achat.

## Règles de fonctionnement

- La machine accepte les pièces de 0,10 €, 0,20 €, 0,50 €, 1 € et 2 €.
- Les prix sont stockés en centimes (`150` pour 1,50 €) afin d'éviter les erreurs
  d'arrondi des nombres flottants.
- L'utilisateur insère des pièces, puis choisit un produit.
- La machine rend la monnaie avec les pièces réellement disponibles.
- Si le rendu est impossible, l'achat est refusé et le crédit est conservé.
- La version JSON enregistre le stock des produits et des pièces dans
  `etat.json`, et ajoute chaque vente à l'historique.
- La version procédurale applique les mêmes règles, mais sans fichier : les
  données disparaissent quand le programme se termine.

## Fichiers

| Fichier | Rôle |
|---------|------|
| `distributeur.py` | version JSON, orientée objet |
| `distributeur_procedural.py` | version sans JSON, procédurale |
| `produits.json` | catalogue utilisé par la version JSON |
| `etat.json` | stock des pièces et ventes de la version JSON |

## Choisir entre les deux versions

La version procédurale est plus courte : elle montre comment organiser le même
programme avec des fonctions et des dictionnaires, sans classes ni fichiers.
Elle est pratique pour réviser les fonctions, les boucles et les exceptions.

La version JSON montre la suite : des classes, la lecture et l'écriture de
fichiers, et la persistance des données. C'est celle qui se rapproche d'une
véritable application.

## Lancer le programme

### Version avec JSON

Dans VSCode :

1. Ouvrir le dossier `projet`.
2. Ouvrir `distributeur.py`.
3. Vérifier l'interpréteur avec `Python: Select Interpreter`.
4. Cliquer sur le bouton d'exécution ou utiliser `Ctrl+F5`.
5. Le terminal intégré affiche le menu.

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

Dans VSCode, ouvrir `distributeur_procedural.py`, puis l'exécuter de la même
façon. Dans un terminal :

```bash
cd projet
python3 distributeur_procedural.py
```

Sous Windows :

```bat
cd projet
python distributeur_procedural.py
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

La version procédurale repart automatiquement de zéro à chaque lancement : elle
n'a rien à réinitialiser.

Pour la version JSON, remplacez `etat.json` par :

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

Dans la version JSON, le catalogue se modifie directement dans `produits.json`.
Chaque produit possède un `id`, un `nom`, un `prix` en centimes et un `stock`.
Dans la version procédurale, le catalogue est créé par la fonction
`creer_catalogue()`.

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
