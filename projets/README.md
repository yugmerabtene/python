# Projet — Distributeur de snacks et de café

Ce dossier contient les corrections du projet, organisées en quatre itérations.
Chaque itération est un programme complet que l'on peut lancer séparément.

```text
projets/
├── procedural/
│   ├── iteration-01/  procédural, données en mémoire
│   └── iteration-02/  procédural, persistance JSON
└── poo/
    ├── iteration-01/  orienté objet, données en mémoire
    └── iteration-02/  orienté objet, persistance JSON
```

Les énoncés correspondants se trouvent dans :

- [`29b-lab-distributeur-procedural.md`](../29b-lab-distributeur-procedural.md)
  pour les deux itérations procédurales ;
- [`40-projet-distributeur-POO.md`](../40-projet-distributeur-POO.md) pour les deux
  itérations orientées objet.

## Règles de fonctionnement

- La machine accepte les pièces de 0,10 €, 0,20 €, 0,50 €, 1 € et 2 €.
- Les prix sont stockés en centimes (`150` pour 1,50 €) afin d'éviter les erreurs
  d'arrondi des nombres flottants.
- L'utilisateur insère des pièces, puis choisit un produit.
- La machine rend la monnaie avec les pièces réellement disponibles.
- Si le rendu est impossible, l'achat est refusé et le crédit est conservé.
- Un achat ne modifie le stock et l'historique que si le rendu est possible.

## Les quatre itérations

| Dossier | Organisation | Persistance |
|---------|--------------|-------------|
| `procedural/iteration-01` | fonctions et dictionnaires | aucune, tout en mémoire |
| `procedural/iteration-02` | fonctions et dictionnaires | `produits.json` et `etat.json` |
| `poo/iteration-01` | classes `Produit` et `Distributeur` | aucune, tout en mémoire |
| `poo/iteration-02` | classes `Produit` et `Distributeur` | `produits.json` et `etat.json` |

Les deux itérations `iteration-02` contiennent les mêmes fichiers de données :

- `produits.json` : catalogue et stock des produits ;
- `etat.json` : stock des pièces et historique des ventes.

Le programme utilise `Path(__file__).resolve().parent`, donc il retrouve ses
fichiers JSON même s'il est lancé depuis un autre dossier.

## Lancer une itération

Dans un terminal, depuis la racine du cours :

```bash
python3 projets/poo/iteration-02/distributeur.py
```

Pour la version procédurale sans JSON :

```bash
python3 projets/procedural/iteration-01/distributeur.py
```

Sous Windows, remplacer `python3` par `python`.

Dans VSCode :

1. Ouvrir le dossier du cours.
2. Ouvrir le fichier `distributeur.py` de l'itération voulue.
3. Choisir l'interpréteur avec `Python: Select Interpreter`.
4. Lancer avec le bouton d'exécution ou `Ctrl+F5`.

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

Les itérations `iteration-01` repartent automatiquement de zéro à chaque
lancement : elles n'ont rien à réinitialiser.

Pour une itération `iteration-02`, remplacer `etat.json` par :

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

Le catalogue se modifie directement dans `produits.json`. Chaque produit
possède un `id`, un `nom`, un `prix` en centimes et un `stock`.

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
