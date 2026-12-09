"""Distributeur de snacks et de café, version procédurale avec JSON.

Cette version conserve l'organisation procédurale : un dictionnaire `etat` et
des fonctions. Elle ajoute la persistance dans deux fichiers JSON :

- `produits.json` : catalogue et stock des produits ;
- `etat.json` : stock des pièces et historique des ventes.

Organisation du fichier :
1. constantes et chemins ;
2. chargement et sauvegarde ;
3. affichage et calcul du rendu ;
4. opérations de la machine ;
5. interface en ligne de commande.
"""

import json
import os
from pathlib import Path

# Coupures acceptées, en centimes.
PIECES = (10, 20, 50, 100, 200)

# Les chemins sont construits à partir du fichier : le programme fonctionne même
# s'il est lancé depuis un autre dossier.
DOSSIER = Path(__file__).resolve().parent
CATALOGUE = DOSSIER / "produits.json"
ETAT = DOSSIER / "etat.json"


def creer_catalogue():
    """Renvoie un catalogue neuf, utilisé si les fichiers n'existent pas."""
    return [
        {"id": 1, "nom": "Café", "prix": 150, "stock": 5},
        {"id": 2, "nom": "Snack", "prix": 200, "stock": 4},
        {"id": 3, "nom": "Eau", "prix": 100, "stock": 6},
        {"id": 4, "nom": "Thé", "prix": 120, "stock": 3},
    ]


def creer_stock_pieces():
    """Renvoie le stock initial de pièces de la machine."""
    return {10: 20, 20: 20, 50: 10, 100: 10, 200: 5}


def sauvegarder_json(chemin, data):
    """Écrit data dans chemin via un fichier temporaire, puis remplace."""
    chemin = Path(chemin)
    temporaire = chemin.with_suffix(chemin.suffix + ".tmp")
    with temporaire.open("w", encoding="utf-8") as fichier:
        json.dump(data, fichier, ensure_ascii=False, indent=2)
        fichier.write("\n")
        fichier.flush()
        os.fsync(fichier.fileno())
    os.replace(temporaire, chemin)


def charger_etat():
    """Charge le catalogue et l'état depuis les fichiers JSON."""
    if CATALOGUE.exists():
        with CATALOGUE.open(encoding="utf-8") as fichier:
            produits = json.load(fichier)
    else:
        produits = creer_catalogue()

    if ETAT.exists():
        with ETAT.open(encoding="utf-8") as fichier:
            data = json.load(fichier)

        # Les clés JSON sont des chaînes : on les convertit en entiers.
        stock_pieces = {
            int(piece): int(nombre)
            for piece, nombre in data.get("stock_pieces", {}).items()
        }
        for piece in PIECES:
            stock_pieces.setdefault(piece, 0)
    else:
        data = {}
        stock_pieces = creer_stock_pieces()

    return {
        "produits": produits,
        "stock_pieces": stock_pieces,
        "ventes": data.get("ventes", []),
        "credit": 0,
        "pieces_inserees": {},
    }


def sauvegarder_etat(etat):
    """Écrit le catalogue et l'état courant dans les fichiers JSON."""
    sauvegarder_json(CATALOGUE, etat["produits"])
    data = {
        "stock_pieces": {
            str(piece): nombre for piece, nombre in etat["stock_pieces"].items()
        },
        "ventes": etat["ventes"],
    }
    sauvegarder_json(ETAT, data)


def formater_montant(centimes):
    """Formate un montant en centimes avec la virgule décimale française."""
    return f"{centimes / 100:.2f}".replace(".", ",")


def formater_pieces(pieces):
    """Renvoie une chaîne lisible à partir d'un dictionnaire {centimes: nombre}."""
    if not pieces:
        return "aucune pièce"

    morceaux = [
        f"{nombre} x {formater_montant(valeur)} €"
        for valeur, nombre in sorted(pieces.items(), reverse=True)
    ]
    return ", ".join(morceaux)


def calculer_rendu(montant, stock_pieces):
    """Cherche une combinaison de pièces disponible pour rendre montant.

    Renvoie un dictionnaire {centimes: nombre} ou None si le rendu est
    impossible. La programmation dynamique respecte le stock de chaque coupure
    et minimise le nombre de pièces rendues.
    """
    if montant < 0:
        raise ValueError("montant négatif")
    if montant == 0:
        return {}

    pieces = [p for p in PIECES if stock_pieces.get(p, 0) > 0]
    infini = float("inf")
    nombre_types = len(pieces)

    dp = [[infini] * (montant + 1) for _ in range(nombre_types + 1)]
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

    if dp[nombre_types][montant] == infini:
        return None

    rendu = {}
    reste = montant
    for i in range(nombre_types, 0, -1):
        piece = pieces[i - 1]
        maximum = stock_pieces[piece]
        for nombre in range(min(maximum, reste // piece), -1, -1):
            if dp[i - 1][reste - nombre * piece] + nombre == dp[i][reste]:
                if nombre:
                    rendu[piece] = nombre
                reste -= nombre * piece
                break

    return dict(sorted(rendu.items(), reverse=True))


def afficher_catalogue(etat):
    """Affiche tous les produits avec leur prix et leur stock."""
    print("\nCatalogue")
    print("-" * 56)
    for produit in etat["produits"]:
        etat_produit = "disponible" if produit["stock"] > 0 else "épuisé"
        print(
            f"{produit['id']}. {produit['nom']:<10} "
            f"{formater_montant(produit['prix']):>5} €  "
            f"({produit['stock']} en stock, {etat_produit})"
        )
    print("-" * 56)


def afficher_pieces(etat):
    """Affiche les coupures acceptées et le stock de la machine."""
    print("Pièces acceptées : 0,10 €  0,20 €  0,50 €  1,00 €  2,00 €")
    print("Pièces dans la machine :", formater_pieces(etat["stock_pieces"]))


def trouver_produit(etat, identifiant):
    """Renvoie le produit correspondant à l'identifiant, ou None."""
    for produit in etat["produits"]:
        if produit["id"] == identifiant:
            return produit
    return None


def stock_avec_insertion(etat):
    """Stock de pièces simulé en incluant les pièces déjà insérées."""
    stock = dict(etat["stock_pieces"])
    for piece, nombre in etat["pieces_inserees"].items():
        stock[piece] = stock.get(piece, 0) + nombre
    return stock


def inserer_piece(etat, piece):
    """Ajoute une pièce au crédit de la transaction en cours."""
    if piece not in PIECES:
        raise ValueError("pièce non acceptée")
    etat["pieces_inserees"][piece] = etat["pieces_inserees"].get(piece, 0) + 1
    etat["credit"] += piece


def acheter(etat, identifiant):
    """Effectue un achat, sauvegarde l'état et renvoie le détail du rendu."""
    produit = trouver_produit(etat, identifiant)
    if produit is None:
        raise ValueError("produit inconnu")
    if produit["stock"] <= 0:
        raise ValueError("produit épuisé")
    if etat["credit"] < produit["prix"]:
        manque = produit["prix"] - etat["credit"]
        raise ValueError(f"il manque {formater_montant(manque)} €")

    # On calcule le rendu avant toute modification : si c'est impossible, la
    # transaction est refusée et le crédit reste disponible.
    montant_rendu = etat["credit"] - produit["prix"]
    rendu = calculer_rendu(montant_rendu, stock_avec_insertion(etat))
    if rendu is None:
        raise ValueError(
            "rendu impossible avec les pièces disponibles, "
            "ajoutez une pièce ou annulez"
        )

    for piece, nombre in etat["pieces_inserees"].items():
        etat["stock_pieces"][piece] = etat["stock_pieces"].get(piece, 0) + nombre
    for piece, nombre in rendu.items():
        etat["stock_pieces"][piece] -= nombre

    produit["stock"] -= 1
    etat["ventes"].append(
        {
            "produit": produit["nom"],
            "prix_centimes": produit["prix"],
            "insere_centimes": etat["credit"],
            "rendu_centimes": montant_rendu,
            "rendu_detail": {str(p): n for p, n in rendu.items()},
        }
    )

    etat["credit"] = 0
    etat["pieces_inserees"] = {}
    sauvegarder_etat(etat)
    return produit, montant_rendu, rendu


def annuler(etat):
    """Rend le crédit en cours, sauvegarde l'état et remet la transaction à zéro."""
    if etat["credit"] == 0:
        return {}

    rendu = calculer_rendu(etat["credit"], stock_avec_insertion(etat))
    if rendu is None:
        raise RuntimeError("rendu impossible")

    for piece, nombre in etat["pieces_inserees"].items():
        etat["stock_pieces"][piece] = etat["stock_pieces"].get(piece, 0) + nombre
    for piece, nombre in rendu.items():
        etat["stock_pieces"][piece] -= nombre

    etat["credit"] = 0
    etat["pieces_inserees"] = {}
    sauvegarder_etat(etat)
    return rendu


def demander_entier(prompt):
    """Demande un entier jusqu'à ce que la saisie soit valide."""
    while True:
        texte = input(prompt).strip()
        try:
            return int(texte)
        except ValueError:
            print("Entier attendu, réessayez.")


def main():
    """Boucle principale du menu en ligne de commande."""
    etat = charger_etat()

    while True:
        print()
        print(f"Crédit : {formater_montant(etat['credit'])} €")
        print("1. Afficher le catalogue")
        print("2. Insérer une pièce")
        print("3. Acheter un produit")
        print("4. Annuler et récupérer la monnaie")
        print("0. Quitter")
        choix = input("Votre choix : ").strip()

        try:
            if choix == "1":
                afficher_catalogue(etat)
            elif choix == "2":
                afficher_pieces(etat)
                piece = demander_entier(
                    "Pièce en centimes (10, 20, 50, 100, 200) : "
                )
                inserer_piece(etat, piece)
                print(f"Crédit : {formater_montant(etat['credit'])} €")
            elif choix == "3":
                afficher_catalogue(etat)
                identifiant = demander_entier("Numéro du produit : ")
                produit, montant, rendu = acheter(etat, identifiant)
                print(f"Produit distribué : {produit['nom']}")
                if montant:
                    print(f"Rendu : {formater_pieces(rendu)}")
                else:
                    print("Aucun rendu.")
            elif choix == "4":
                rendu = annuler(etat)
                print(f"Rendu : {formater_pieces(rendu)}")
            elif choix == "0":
                break
            else:
                print("Choix inconnu.")
        except (ValueError, RuntimeError) as erreur:
            print(f"Erreur : {erreur}")

    # Si l'utilisateur quitte avec du crédit, on le lui rend avant de sortir.
    if etat["credit"]:
        rendu = annuler(etat)
        print(f"Rendu du crédit restant : {formater_pieces(rendu)}")
    print("Au revoir.")


if __name__ == "__main__":
    # Le garde permet d'importer le fichier sans lancer le menu.
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print("\nAu revoir.")
