"""Distributeur de snacks et de café.

Le programme lit le catalogue dans produits.json et l'état de la machine dans
etat.json. Tous les montants sont exprimés en centimes pour éviter les erreurs
d'arrondi des nombres flottants.
"""

import json
from pathlib import Path

PIECES = (10, 20, 50, 100, 200)
DOSSIER = Path(__file__).resolve().parent
CATALOGUE = DOSSIER / "produits.json"
ETAT = DOSSIER / "etat.json"


def formater_pieces(pieces):
    """Renvoie une chaîne lisible à partir d'un dictionnaire {centimes: nombre}."""
    if not pieces:
        return "aucune pièce"
    morceaux = [
        f"{nombre} x {valeur / 100:.2f} €"
        for valeur, nombre in sorted(pieces.items(), reverse=True)
    ]
    return ", ".join(morceaux)


def calculer_rendu(montant, stock_pieces):
    """Cherche une combinaison de pièces disponible pour rendre montant.

    Renvoie un dictionnaire {centimes: nombre} ou None si le rendu est
    impossible. La recherche minimise le nombre de pièces tout en respectant
    le stock de chaque coupure.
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

    def __str__(self):
        etat = "disponible" if self.disponible else "épuisé"
        return (
            f"{self.identifiant}. {self.nom:<10} "
            f"{self.prix / 100:>5.2f} €  ({self.stock} en stock, {etat})"
        )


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

    def afficher_catalogue(self):
        print("\nCatalogue")
        print("-" * 56)
        for produit in self.produits:
            print(produit)
        print("-" * 56)

    def afficher_pieces(self):
        print("Pièces acceptées : 0,10 €  0,20 €  0,50 €  1,00 €  2,00 €")
        print("Pièces dans la machine :", formater_pieces(self.stock_pieces))

    def trouver_produit(self, identifiant):
        for produit in self.produits:
            if produit.identifiant == identifiant:
                return produit
        return None

    def inserer_piece(self, piece):
        if piece not in PIECES:
            raise ValueError("pièce non acceptée")
        self.pieces_inserees[piece] = self.pieces_inserees.get(piece, 0) + 1
        self.credit += piece

    def stock_avec_insertion(self):
        stock = dict(self.stock_pieces)
        for piece, nombre in self.pieces_inserees.items():
            stock[piece] = stock.get(piece, 0) + nombre
        return stock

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
            raise ValueError(
                "rendu impossible avec les pièces disponibles, "
                "ajoutez une pièce ou annulez"
            )

        for piece, nombre in self.pieces_inserees.items():
            self.stock_pieces[piece] = self.stock_pieces.get(piece, 0) + nombre
        for piece, nombre in rendu.items():
            self.stock_pieces[piece] -= nombre

        produit.stock -= 1
        self.ventes.append(
            {
                "produit": produit.nom,
                "prix_centimes": produit.prix,
                "insere_centimes": self.credit,
                "rendu_centimes": montant_rendu,
                "rendu_detail": {str(p): n for p, n in rendu.items()},
            }
        )

        self.credit = 0
        self.pieces_inserees = {}
        self.sauvegarder()
        return produit, montant_rendu, rendu

    def annuler(self):
        if self.credit == 0:
            return {}
        rendu = calculer_rendu(self.credit, self.stock_avec_insertion())
        if rendu is None:
            raise RuntimeError("rendu impossible")

        for piece, nombre in self.pieces_inserees.items():
            self.stock_pieces[piece] = self.stock_pieces.get(piece, 0) + nombre
        for piece, nombre in rendu.items():
            self.stock_pieces[piece] -= nombre

        self.credit = 0
        self.pieces_inserees = {}
        self.sauvegarder()
        return rendu


def demander_entier(prompt):
    while True:
        texte = input(prompt).strip()
        try:
            return int(texte)
        except ValueError:
            print("Entier attendu, réessayez.")


def main():
    distributeur = Distributeur()

    while True:
        print()
        print(f"Crédit : {distributeur.credit / 100:.2f} €")
        print("1. Afficher le catalogue")
        print("2. Insérer une pièce")
        print("3. Acheter un produit")
        print("4. Annuler et récupérer la monnaie")
        print("0. Quitter")
        choix = input("Votre choix : ").strip()

        try:
            if choix == "1":
                distributeur.afficher_catalogue()
            elif choix == "2":
                distributeur.afficher_pieces()
                piece = demander_entier(
                    "Pièce en centimes (10, 20, 50, 100, 200) : "
                )
                distributeur.inserer_piece(piece)
                print(f"Crédit : {distributeur.credit / 100:.2f} €")
            elif choix == "3":
                distributeur.afficher_catalogue()
                identifiant = demander_entier("Numéro du produit : ")
                produit, montant, rendu = distributeur.acheter(identifiant)
                print(f"Produit distribué : {produit.nom}")
                if montant:
                    print(f"Rendu : {formater_pieces(rendu)}")
                else:
                    print("Aucun rendu.")
            elif choix == "4":
                rendu = distributeur.annuler()
                print(f"Rendu : {formater_pieces(rendu)}")
            elif choix == "0":
                break
            else:
                print("Choix inconnu.")
        except (ValueError, RuntimeError) as erreur:
            print(f"Erreur : {erreur}")

    if distributeur.credit:
        rendu = distributeur.annuler()
        print(f"Rendu du crédit restant : {formater_pieces(rendu)}")
    print("Au revoir.")


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print("\nAu revoir.")
