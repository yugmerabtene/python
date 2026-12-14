"""Distributeur de snacks et de café, version procédurale sans JSON.

Cette version garde toutes les données en mémoire : le catalogue, le stock de
pièces et les ventes sont perdus à la fermeture du programme. Elle montre le
même projet avec des fonctions et des dictionnaires, sans classes et sans
fichiers.

Organisation du fichier :
1. constantes et création des données ;
2. fonctions d'affichage ;
3. calcul du rendu de monnaie ;
4. opérations de la machine ;
5. interface en ligne de commande.
"""

from functools import lru_cache

# Coupures acceptées, en centimes.
PIECES = (10, 20, 50, 100, 200)


def creer_catalogue():
    """Renvoie un catalogue neuf, indépendant de l'état précédent."""
    return [
        {"id": 1, "nom": "Café", "prix": 150, "stock": 5},
        {"id": 2, "nom": "Snack", "prix": 200, "stock": 4},
        {"id": 3, "nom": "Eau", "prix": 100, "stock": 6},
        {"id": 4, "nom": "Thé", "prix": 120, "stock": 3},
    ]


def creer_stock_pieces():
    """Renvoie le stock initial de pièces de la machine."""
    return {10: 20, 20: 20, 50: 10, 100: 10, 200: 5}


def creer_etat():
    """Regroupe les données modifiables de la machine."""
    return {
        "produits": creer_catalogue(),
        "stock_pieces": creer_stock_pieces(),
        "ventes": [],
        "credit": 0,
        "pieces_inserees": {},
    }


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
    """Rend `montant` avec le moins de pièces possible.

    Renvoie un dictionnaire {centimes: nombre}, ou None si c'est impossible.
    On essaie chaque quantité de la coupure courante, puis on laisse les
    coupures suivantes faire le reste. `lru_cache` évite de recalculer deux fois
    le même sous-problème (programmation dynamique descendante).
    """
    if montant < 0:
        raise ValueError("montant négatif")
    if montant == 0:
        return {}

    pieces = [p for p in PIECES if stock_pieces.get(p, 0) > 0]

    @lru_cache(maxsize=None)
    def meilleur(reste, index):
        if reste == 0:
            return 0, ()
        if index == len(pieces):
            return None

        piece = pieces[index]
        maximum = min(stock_pieces[piece], reste // piece)
        resultat = None
        for nombre in range(maximum + 1):
            suite = meilleur(reste - nombre * piece, index + 1)
            if suite is None:
                continue
            total, choix = suite
            candidat = total + nombre, ((piece, nombre),) + choix
            if resultat is None or candidat[0] < resultat[0]:
                resultat = candidat
        return resultat

    solution = meilleur(montant, 0)
    if solution is None:
        return None

    _, choix = solution
    rendu = {piece: nombre for piece, nombre in choix if nombre}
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


def finaliser_transaction(etat, rendu):
    """Encaisse les pièces insérées, retire le rendu puis remet la transaction à zéro."""
    for piece, nombre in etat["pieces_inserees"].items():
        etat["stock_pieces"][piece] = etat["stock_pieces"].get(piece, 0) + nombre
    for piece, nombre in rendu.items():
        etat["stock_pieces"][piece] -= nombre

    etat["credit"] = 0
    etat["pieces_inserees"] = {}


def acheter(etat, identifiant):
    """Effectue un achat et renvoie (produit, montant rendu, détail du rendu)."""
    produit = trouver_produit(etat, identifiant)
    if produit is None:
        raise ValueError("produit inconnu")
    if produit["stock"] == 0:
        raise ValueError("produit épuisé")

    insere = etat["credit"]
    if insere < produit["prix"]:
        manque = produit["prix"] - insere
        raise ValueError(f"il manque {formater_montant(manque)} €")

    montant_rendu = insere - produit["prix"]
    rendu = calculer_rendu(montant_rendu, stock_avec_insertion(etat))
    if rendu is None:
        raise ValueError(
            "rendu impossible avec les pièces disponibles, "
            "ajoutez une pièce ou annulez"
        )

    finaliser_transaction(etat, rendu)
    produit["stock"] -= 1
    etat["ventes"].append(
        {
            "produit": produit["nom"],
            "prix_centimes": produit["prix"],
            "insere_centimes": insere,
            "rendu_centimes": montant_rendu,
            "rendu_detail": {str(p): n for p, n in rendu.items()},
        }
    )
    return produit, montant_rendu, rendu


def annuler(etat):
    """Rend le crédit en cours et remet la transaction à zéro."""
    if etat["credit"] == 0:
        return {}

    rendu = calculer_rendu(etat["credit"], stock_avec_insertion(etat))
    if rendu is None:
        raise RuntimeError("rendu impossible")

    finaliser_transaction(etat, rendu)
    return rendu


def demander_entier(prompt):
    """Demande un entier jusqu'à ce que la saisie soit valide."""
    while True:
        texte = input(prompt).strip()
        try:
            return int(texte)
        except ValueError:
            print("Entier attendu, réessayez.")


def afficher_menu(etat):
    """Affiche le menu principal et le crédit courant."""
    print()
    print(f"Crédit : {formater_montant(etat['credit'])} €")
    print("1. Afficher le catalogue")
    print("2. Insérer une pièce")
    print("3. Acheter un produit")
    print("4. Annuler et récupérer la monnaie")
    print("0. Quitter")


def main():
    """Boucle principale du menu en ligne de commande."""
    etat = creer_etat()

    while True:
        afficher_menu(etat)
        choix = input("Votre choix : ").strip()

        try:
            match choix:
                case "1":
                    afficher_catalogue(etat)
                case "2":
                    afficher_pieces(etat)
                    piece = demander_entier(
                        "Pièce en centimes (10, 20, 50, 100, 200) : "
                    )
                    inserer_piece(etat, piece)
                    print(f"Crédit : {formater_montant(etat['credit'])} €")
                case "3":
                    afficher_catalogue(etat)
                    identifiant = demander_entier("Numéro du produit : ")
                    produit, montant, rendu = acheter(etat, identifiant)
                    print(f"Produit distribué : {produit['nom']}")
                    if montant:
                        print(f"Rendu : {formater_pieces(rendu)}")
                    else:
                        print("Aucun rendu.")
                case "4":
                    rendu = annuler(etat)
                    print(f"Rendu : {formater_pieces(rendu)}")
                case "0":
                    break
                case _:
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
