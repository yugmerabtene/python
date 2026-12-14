"""Distributeur simple en ligne de commande.

Le catalogue et les ventes sont dans donnees.json. Le programme est
procédural : des fonctions, aucune classe. Les montants sont en centimes.
"""

# Conception :
# - objectif : lire le catalogue, encaisser, distribuer, rendre la monnaie,
#   puis sauvegarder l'état ;
# - données : {"produits": [{id, nom, prix, stock}], "ventes": [...]} ;
# - montants en centimes entiers (pas de flottants) ;
# - un achat refusé ne modifie ni le stock, ni les ventes, ni le crédit ;
# - on sauvegarde seulement après un achat réussi ;
# - le rendu est calculé avant de décrémenter le stock ;
# - découpage : charger/sauvegarder, formater, affichage, saisie, achat, main.

import json
from pathlib import Path

# Pièces acceptées, en centimes.
PIECES = (10, 20, 50, 100)

# Chemin du JSON, calculé depuis le dossier du script.
CHEMIN = Path(__file__).resolve().parent / "donnees.json"


def etat_initial():
    """Renvoie un état neuf : 5 produits à stock 10, aucune vente."""
    return {
        "produits": [
            {"id": 1, "nom": "Eau Plancoët", "prix": 50, "stock": 10},
            {"id": 2, "nom": "Crêpe", "prix": 200, "stock": 10},
            {"id": 3, "nom": "Kouign-amann", "prix": 150, "stock": 10},
            {"id": 4, "nom": "Breizh Cola", "prix": 200, "stock": 10},
            {"id": 5, "nom": "Palet breton", "prix": 280, "stock": 10},
        ],
        "ventes": [],
    }


def charger(chemin=CHEMIN):
    """Lit le JSON ; renvoie un état neuf si le fichier est absent."""
    chemin = Path(chemin)
    # Fichier absent = premier lancement : on repart d'un état neuf.
    if not chemin.exists():
        return etat_initial()
    with chemin.open(encoding="utf-8") as fichier:
        return json.load(fichier)


def sauvegarder(data, chemin=CHEMIN):
    """Écrit l'état dans le fichier JSON."""
    with Path(chemin).open("w", encoding="utf-8") as fichier:
        json.dump(data, fichier, ensure_ascii=False, indent=2)
        fichier.write("\n")


def formater_montant(centimes):
    """Convertit des centimes en texte : 150 -> 1,50 €."""
    euros, cents = divmod(centimes, 100)
    return f"{euros},{cents:02d} €"


def afficher_produits(produits):
    """Parcourt la liste et affiche chaque produit."""
    for produit in produits:
        # Un stock nul doit être annoncé clairement.
        etat = "épuisé" if produit["stock"] <= 0 else f"{produit['stock']} en stock"
        prix = formater_montant(produit["prix"])
        print(f"{produit['id']:>2}. {produit['nom']:<24} {prix:>8}  ({etat})")


def demander_entier(message):
    """Demande un entier et redemande si la saisie est invalide."""
    while True:
        try:
            return int(input(message))
        except ValueError:
            print("Saisie invalide, recommencez.")


def acheter(data, credit, identifiant):
    """Cherche le produit dans la liste, met à jour le stock et les ventes.

    Renvoie ``(produit, montant_rendu)``. Lève ``ValueError`` si le produit
    est inconnu, épuisé ou si le crédit est insuffisant.
    """
    produit = None
    for p in data["produits"]:
        if p["id"] == identifiant:
            produit = p
            break

    # On valide tout avant de modifier : un refus ne laisse aucune trace.
    if produit is None:
        raise ValueError("produit inconnu")
    if produit["stock"] <= 0:
        raise ValueError("produit épuisé")
    if credit < produit["prix"]:
        raise ValueError(f"il manque {formater_montant(produit['prix'] - credit)}")

    # Le rendu est calculé avant de décrémenter le stock.
    montant_rendu = credit - produit["prix"]
    produit["stock"] -= 1
    data["ventes"].append({
        "id": produit["id"],
        "nom": produit["nom"],
        "prix": produit["prix"],
        "insere": credit,
        "rendu": montant_rendu,
    })
    return produit, montant_rendu


def main():
    """Boucle principale et menu."""
    data = charger()
    credit = 0

    while True:
        print(f"\nCrédit : {formater_montant(credit)}")
        print("1. Afficher les produits")
        print("2. Insérer une pièce")
        print("3. Acheter un produit")
        print("0. Quitter")

        choix = demander_entier("Votre choix : ")

        match choix:
            case 1:
                afficher_produits(data["produits"])
            case 2:
                piece = demander_entier("Pièce (10, 20, 50, 100) : ")
                if piece in PIECES:
                    credit += piece
                else:
                    print("Erreur : pièce non acceptée")
            case 3:
                identifiant = demander_entier("Identifiant du produit : ")
                try:
                    produit, montant_rendu = acheter(data, credit, identifiant)
                except ValueError as erreur:
                    print(f"Erreur : {erreur}")
                else:
                    # Succès : le crédit repart à zéro et l'état est sauvegardé.
                    credit = 0
                    sauvegarder(data)
                    print(f"Produit distribué : {produit['nom']}")
                    print(f"Rendu : {formater_montant(montant_rendu)}")
            case 0:
                # On rend le crédit restant avant de quitter.
                if credit > 0:
                    print(f"Rendu : {formater_montant(credit)}")
                print("Au revoir.")
                break
            case _:
                print("Choix invalide.")


if __name__ == "__main__":
    main()
