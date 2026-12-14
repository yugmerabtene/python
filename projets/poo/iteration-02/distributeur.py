"""Distributeur de snacks et de café.

Le programme lit le catalogue dans produits.json et l'état de la machine dans
etat.json. Tous les montants sont exprimés en centimes pour éviter les erreurs
d'arrondi des nombres flottants.

Organisation du fichier :
1. constantes et chemins ;
2. fonctions de calcul (formatage et rendu de monnaie) ;
3. classe Produit ;
4. classe Distributeur (état, achat, annulation, sauvegarde) ;
5. interface en ligne de commande.
"""

import json
import os
from pathlib import Path

# Coupures acceptées, en centimes. L'ordre croissant sera utilisé par le calcul
# de rendu ; l'affichage, lui, trie du plus grand au plus petit.
PIECES = (10, 20, 50, 100, 200)

# Stock initial utilisé quand etat.json n'existe pas encore.
STOCK_INITIAL = {10: 20, 20: 20, 50: 10, 100: 10, 200: 5}

# On construit les chemins à partir du fichier lui-même : le programme fonctionne
# donc même si on le lance depuis un autre dossier.
DOSSIER = Path(__file__).resolve().parent
CATALOGUE = DOSSIER / "produits.json"
ETAT = DOSSIER / "etat.json"


def formater_montant(centimes):
    """Formate un montant en centimes avec la virgule décimale française."""
    return f"{centimes / 100:.2f}".replace(".", ",")


def formater_pieces(pieces):
    """Renvoie une chaîne lisible à partir d'un dictionnaire {centimes: nombre}."""
    if not pieces:
        return "aucune pièce"

    # Les montants sont stockés en centimes ; on divise par 100 uniquement pour
    # l'affichage. Le tri décroissant montre d'abord les plus grosses pièces.
    morceaux = [
        f"{nombre} x {formater_montant(valeur)} €"
        for valeur, nombre in sorted(pieces.items(), reverse=True)
    ]
    return ", ".join(morceaux)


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


def calculer_rendu(montant, stock_pieces):
    """Cherche une combinaison de pièces disponible pour rendre montant.

    Renvoie un dictionnaire {centimes: nombre} ou None si le rendu est
    impossible. La recherche minimise le nombre de pièces tout en respectant
    le stock de chaque coupure.

    Une stratégie gloutonne ne suffit pas : avec une pièce de 50 et trois pièces
    de 20, rendre 60 doit utiliser trois pièces de 20, pas la pièce de 50 qui
    bloquerait le reste. On utilise donc une programmation dynamique bornée par
    le stock.
    """
    if montant < 0:
        raise ValueError("montant négatif")
    if montant == 0:
        return {}

    # On ne garde que les coupures réellement disponibles.
    pieces = [p for p in PIECES if stock_pieces.get(p, 0) > 0]
    infini = float("inf")
    nombre_types = len(pieces)

    # dp[i][cible] = nombre minimal de pièces pour faire "cible" avec les i
    # premières coupures. La ligne 0 ne peut faire que 0.
    dp = [[infini] * (montant + 1) for _ in range(nombre_types + 1)]
    dp[0][0] = 0

    for i, piece in enumerate(pieces, start=1):
        maximum = stock_pieces[piece]
        for cible in range(montant + 1):
            # Cas où on n'utilise aucune pièce de cette coupure.
            meilleur = dp[i - 1][cible]

            # On essaie 1, 2, ... pièces, sans dépasser le stock ni la cible.
            limite = min(maximum, cible // piece)
            for nombre in range(1, limite + 1):
                precedent = dp[i - 1][cible - nombre * piece]
                if precedent + nombre < meilleur:
                    meilleur = precedent + nombre
            dp[i][cible] = meilleur

    # Aucune combinaison ne permet d'atteindre exactement le montant.
    if dp[nombre_types][montant] == infini:
        return None

    # Reconstruction : on relit le tableau depuis la fin pour retrouver les
    # coupures choisies, sans refaire une recherche complète.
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

    # Dictionnaire trié du plus grand au plus petit pour un affichage stable.
    return dict(sorted(rendu.items(), reverse=True))


class Produit:
    """Un produit du catalogue, avec son prix et son stock en centimes."""

    def __init__(self, identifiant, nom, prix, stock):
        self.identifiant = identifiant
        self.nom = nom
        self.prix = prix
        self.stock = stock

    @classmethod
    def depuis_dict(cls, data):
        """Construit un Produit à partir d'un dictionnaire JSON."""
        return cls(data["id"], data["nom"], data["prix"], data["stock"])

    def vers_dict(self):
        """Renvoie la représentation JSON du produit."""
        return {
            "id": self.identifiant,
            "nom": self.nom,
            "prix": self.prix,
            "stock": self.stock,
        }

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
    """État de la machine et opérations d'achat.

    Le crédit et les pièces insérées sont temporaires : ils ne sont enregistrés
    dans etat.json qu'au moment d'un achat ou d'une annulation.
    """

    def __init__(self, catalogue=CATALOGUE, etat=ETAT):
        self.catalogue_path = Path(catalogue)
        self.etat_path = Path(etat)
        self.produits = []
        self.stock_pieces = {}
        self.ventes = []
        self.credit = 0
        # Pièces introduites pendant la transaction en cours.
        self.pieces_inserees = {}
        self.charger()

    def charger(self):
        """Charge le catalogue et l'état de la machine depuis les fichiers JSON."""
        with self.catalogue_path.open(encoding="utf-8") as fichier:
            self.produits = [Produit.depuis_dict(p) for p in json.load(fichier)]

        # Le fichier d'état peut ne pas exister au premier lancement.
        if self.etat_path.exists():
            with self.etat_path.open(encoding="utf-8") as fichier:
                data = json.load(fichier)

            # Les clés JSON sont des chaînes ; on les convertit en entiers pour
            # pouvoir les comparer aux valeurs de PIECES.
            self.stock_pieces = {
                int(piece): int(nombre)
                for piece, nombre in data.get("stock_pieces", {}).items()
            }
            # On garantit une entrée pour chaque coupure, même absente du fichier.
            for piece in PIECES:
                self.stock_pieces.setdefault(piece, 0)
        else:
            data = {}
            self.stock_pieces = dict(STOCK_INITIAL)

        self.ventes = data.get("ventes", [])

    def sauvegarder(self):
        """Écrit le catalogue et l'état courant dans les fichiers JSON."""
        sauvegarder_json(
            self.catalogue_path,
            [p.vers_dict() for p in self.produits],
        )
        # Les clés de dictionnaire JSON doivent être des chaînes.
        data = {
            "stock_pieces": {
                str(piece): nombre for piece, nombre in self.stock_pieces.items()
            },
            "ventes": self.ventes,
        }
        sauvegarder_json(self.etat_path, data)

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
        """Stock de pièces simulé en incluant les pièces déjà insérées.

        Ces pièces peuvent servir à rendre la monnaie, puisqu'elles sont dans
        la machine au moment du calcul.
        """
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

        # On calcule le rendu avant de modifier le stock : si c'est impossible,
        # la transaction est refusée et le crédit reste disponible.
        montant_rendu = self.credit - produit.prix
        rendu = calculer_rendu(montant_rendu, self.stock_avec_insertion())
        if rendu is None:
            raise ValueError(
                "rendu impossible avec les pièces disponibles, "
                "ajoutez une pièce ou annulez"
            )

        # Les pièces insérées entrent dans la machine, puis on retire celles
        # qui sont rendues au client.
        for piece, nombre in self.pieces_inserees.items():
            self.stock_pieces[piece] = self.stock_pieces.get(piece, 0) + nombre
        for piece, nombre in rendu.items():
            self.stock_pieces[piece] -= nombre

        # Mise à jour du catalogue et de l'historique des ventes.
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

        # La transaction est terminée : on remet le crédit à zéro et on sauvegarde.
        self.credit = 0
        self.pieces_inserees = {}
        self.sauvegarder()
        return produit, montant_rendu, rendu

    def annuler(self):
        """Rend le crédit en cours et remet la transaction à zéro."""
        if self.credit == 0:
            return {}

        rendu = calculer_rendu(self.credit, self.stock_avec_insertion())
        if rendu is None:
            raise RuntimeError("rendu impossible")

        # Même logique que pour un achat : les pièces insérées rejoignent le
        # stock, puis on retire celles qui sont rendues.
        for piece, nombre in self.pieces_inserees.items():
            self.stock_pieces[piece] = self.stock_pieces.get(piece, 0) + nombre
        for piece, nombre in rendu.items():
            self.stock_pieces[piece] -= nombre

        self.credit = 0
        self.pieces_inserees = {}
        self.sauvegarder()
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

        # Les erreurs métier sont transformées en message lisible : le menu
        # continue de tourner au lieu d'afficher une trace Python.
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
