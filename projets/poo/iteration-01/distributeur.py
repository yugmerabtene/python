"""Distributeur de snacks et de café, version orientée objet sans persistance.

Cette version est l'étape 1 du projet orienté objet : les classes `Produit` et
`Distributeur` organisent le code, mais toutes les données restent en mémoire.
Le stock et les ventes sont perdus à la fermeture du programme.

Organisation du fichier :
1. constantes et fonctions de calcul ;
2. classe Produit ;
3. classe Distributeur ;
4. interface en ligne de commande.
"""

# Coupures acceptées, en centimes.
PIECES = (10, 20, 50, 100, 200)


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


class Produit:
    """Un produit du catalogue, avec son prix et son stock en centimes."""

    def __init__(self, identifiant, nom, prix, stock):
        self.identifiant = identifiant
        self.nom = nom
        self.prix = prix
        self.stock = stock

    @property
    def disponible(self):
        """Indique s'il reste au moins une unité en stock."""
        return self.stock > 0

    def __str__(self):
        """Ligne lisible affichée dans le catalogue."""
        etat = "disponible" if self.disponible else "épuisé"
        return (
            f"{self.identifiant}. {self.nom:<10} "
            f"{formater_montant(self.prix):>5} €  ({self.stock} en stock, {etat})"
        )


class Distributeur:
    """État de la machine et opérations d'achat, sans fichier."""

    def __init__(self):
        # Le catalogue et le stock de pièces sont recréés à chaque lancement.
        self.produits = [
            Produit(1, "Café", 150, 5),
            Produit(2, "Snack", 200, 4),
            Produit(3, "Eau", 100, 6),
            Produit(4, "Thé", 120, 3),
        ]
        self.stock_pieces = {10: 20, 20: 20, 50: 10, 100: 10, 200: 5}
        self.ventes = []
        self.credit = 0
        # Pièces introduites pendant la transaction en cours.
        self.pieces_inserees = {}

    def afficher_catalogue(self):
        """Affiche tous les produits avec leur prix et leur stock."""
        print("\nCatalogue")
        print("-" * 56)
        for produit in self.produits:
            print(produit)
        print("-" * 56)

    def afficher_pieces(self):
        """Affiche les coupures acceptées et le stock de la machine."""
        print("Pièces acceptées : 0,10 €  0,20 €  0,50 €  1,00 €  2,00 €")
        print("Pièces dans la machine :", formater_pieces(self.stock_pieces))

    def trouver_produit(self, identifiant):
        """Renvoie le produit correspondant à l'identifiant, ou None."""
        for produit in self.produits:
            if produit.identifiant == identifiant:
                return produit
        return None

    def inserer_piece(self, piece):
        """Ajoute une pièce au crédit de la transaction en cours."""
        if piece not in PIECES:
            raise ValueError("pièce non acceptée")
        self.pieces_inserees[piece] = self.pieces_inserees.get(piece, 0) + 1
        self.credit += piece

    def stock_avec_insertion(self):
        """Stock de pièces simulé en incluant les pièces déjà insérées."""
        stock = dict(self.stock_pieces)
        for piece, nombre in self.pieces_inserees.items():
            stock[piece] = stock.get(piece, 0) + nombre
        return stock

    def acheter(self, identifiant):
        """Effectue un achat et renvoie (produit, montant rendu, détail du rendu)."""
        produit = self.trouver_produit(identifiant)
        if produit is None:
            raise ValueError("produit inconnu")
        if not produit.disponible:
            raise ValueError("produit épuisé")
        if self.credit < produit.prix:
            manque = produit.prix - self.credit
            raise ValueError(f"il manque {formater_montant(manque)} €")

        # On calcule le rendu avant toute modification : si c'est impossible, la
        # transaction est refusée et le crédit reste disponible.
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
        return produit, montant_rendu, rendu

    def annuler(self):
        """Rend le crédit en cours et remet la transaction à zéro."""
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
    distributeur = Distributeur()

    while True:
        print()
        print(f"Crédit : {formater_montant(distributeur.credit)} €")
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
                print(f"Crédit : {formater_montant(distributeur.credit)} €")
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

    # Si l'utilisateur quitte avec du crédit, on le lui rend avant de sortir.
    if distributeur.credit:
        rendu = distributeur.annuler()
        print(f"Rendu du crédit restant : {formater_pieces(rendu)}")
    print("Au revoir.")


if __name__ == "__main__":
    # Le garde permet d'importer le fichier sans lancer le menu.
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print("\nAu revoir.")
