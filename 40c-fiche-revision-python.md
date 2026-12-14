# Fiche de révision — Fondamentaux Python

Synthèse des notions du cours à maîtriser avant un contrôle ou un projet.
Cette fiche ne contient **aucune solution d'exercice** : elle décrit ce qu'il
faut comprendre, savoir expliquer et savoir refaire seul.

> Le but n'est pas de recopier du code, mais d'être capable de l'écrire,
> de le tester et de justifier chaque choix.

---

## 1. Types et variables

Une variable est un nom associé à une valeur. En Python, le type appartient à la
valeur, pas au nom.

| Type | Usage | Exemple de valeur |
|---|---|---|
| `int` | nombres entiers | `0`, `42`, `-7` |
| `float` | nombres à virgule | `3.14`, `0.5` |
| `str` | texte | `"bonjour"` |
| `bool` | vrai ou faux | `True`, `False` |
| `NoneType` | absence de valeur | `None` |
| `list` | suite modifiable | `[1, 2, 3]` |
| `tuple` | suite non modifiable | `("Eau", 50)` |
| `dict` | clés associées à des valeurs | `{"a": 1}` |
| `set` | valeurs uniques, non ordonnées | `{1, 2, 3}` |

Points essentiels :

- une affectation se fait avec `=` ; une comparaison avec `==` ;
- deux valeurs de types différents ne se comparent pas toujours comme prévu ;
- pour les montants, préférer des entiers (centimes) aux flottants, afin d'éviter
  les erreurs d'arrondi ;
- une variable créée dans une fonction est locale à cette fonction.

Questions de contrôle :

- Quelle est la différence entre `=` et `==` ?
- Pourquoi `0.1 + 0.2` ne donne-t-il pas exactement `0.3` ?
- Que vaut une variable à laquelle on n'a rien affecté ?

---

## 2. Opérateurs et conditions

Opérateurs à connaître :

- arithmétiques : addition, soustraction, multiplication, division, division
  entière, modulo, puissance ;
- comparaison : égal, différent, inférieur, supérieur, inférieur ou égal,
  supérieur ou égal ;
- logiques : et, ou, non ;
- appartenance : dans, pas dans.

Une condition renvoie un booléen. Une structure conditionnelle exécute un bloc
si la condition est vraie, un autre sinon.

Tu dois savoir :

- écrire une condition avec plusieurs branches ;
- savoir dans quel ordre les branches sont évaluées ;
- repérer une condition toujours vraie ou toujours fausse ;
- expliquer la différence entre une condition et une affectation.

---

## 3. Boucles

Deux boucles principales :

- la boucle qui parcourt une collection (pour chaque élément) ;
- la boucle qui répète tant qu'une condition est vraie.

Tu dois savoir :

- parcourir une liste, une chaîne ou les paires d'un dictionnaire ;
- utiliser un accumulateur (somme, compteur) ;
- arrêter une boucle volontairement infinie ;
- sortir immédiatement d'une boucle ;
- passer à l'itération suivante ;
- repérer le risque de boucle infinie.

Questions de contrôle :

- Quelle est la différence entre sortir d'une boucle et passer à l'itération
  suivante ?
- Comment parcourt-on les clés, les valeurs, puis les deux à la fois dans un
  dictionnaire ?
- Que se passe-t-il si la condition d'arrêt n'est jamais atteinte ?

---

## 4. Chaînes et formatage

Tu dois savoir :

- créer une chaîne avec des guillemets simples ou doubles ;
- concaténer, répéter, mesurer la longueur ;
- accéder à un caractère et découper une chaîne ;
- mettre en forme un texte avec des valeurs insérées ;
- aligner, arrondir ou compléter un nombre dans un affichage ;
- échapper un guillemet ou un antislash.

Rappels :

- les indices commencent à zéro ;
- une chaîne est non modifiable : toute transformation produit une nouvelle
  chaîne ;
- les méthodes de chaîne ne modifient pas l'original.

---

## 5. Listes

Une liste est une suite ordonnée et modifiable.

Tu dois savoir :

- créer, lire, modifier, ajouter et retirer des éléments ;
- connaître la longueur ;
- parcourir avec ou sans indice ;
- trier, inverser, rechercher ;
- découper une liste ;
- expliquer la différence entre une copie et une référence ;
- éviter de modifier une liste pendant qu'on la parcourt.

Point de vigilance : affecter une liste à une autre variable ne la copie pas.

---

## 6. Tuples

Un tuple est une suite ordonnée et non modifiable. Il est adapté aux valeurs
fixes regroupées, comme une paire nom/prix.

Tu dois savoir :

- créer un tuple ;
- lire ses éléments par indice ;
- le décomposer en plusieurs variables ;
- expliquer pourquoi il est préférable à une liste pour une structure fixe ;
- savoir qu'un tuple peut contenir des valeurs de types différents.

---

## 7. Dictionnaires

Un dictionnaire associe des clés à des valeurs.

Tu dois savoir :

- créer un dictionnaire ;
- accéder à une valeur par sa clé ;
- ajouter, modifier et supprimer une entrée ;
- tester la présence d'une clé ;
- parcourir les clés, les valeurs, ou les deux ;
- gérer une clé absente sans planter ;
- expliquer pourquoi les clés doivent être non modifiables ;
- distinguer la clé `"1"` de l'entier `1`.

Point de vigilance : une saisie utilisateur est une chaîne. Si les clés sont des
chaînes, il faut comparer avec des chaînes.

---

## 8. Ensembles

Un ensemble contient des valeurs uniques, sans ordre.

Tu dois savoir :

- créer un ensemble ;
- ajouter et retirer une valeur ;
- tester l'appartenance ;
- faire une union, une intersection, une différence ;
- expliquer l'intérêt pour éliminer les doublons.

---

## 9. Fonctions

Une fonction regroupe du code réutilisable. Elle reçoit des paramètres et peut
renvoyer un résultat.

Tu dois savoir :

- définir une fonction ;
- appeler une fonction avec des arguments ;
- renvoyer une valeur ;
- comprendre qu'une fonction sans retour renvoie `None` ;
- distinguer une fonction qui affiche d'une fonction qui renvoie ;
- écrire une fonction à responsabilité unique ;
- respecter les noms et l'ordre des paramètres imposés ;
- expliquer la différence entre paramètre et argument.

Erreur classique : appeler une fonction qui renvoie une valeur sans récupérer
cette valeur. Le résultat est alors perdu.

---

## 10. Portée, retour et None

Tu dois savoir :

- expliquer la portée locale d'une variable ;
- comprendre qu'une variable locale n'existe pas en dehors de la fonction ;
- savoir quand utiliser une variable globale (rarement) ;
- distinguer `return` et `print` ;
- reconnaître une fonction qui ne renvoie rien.

Rappels :

- `return` arrête la fonction et renvoie une valeur ;
- sans `return`, la fonction renvoie `None` ;
- `print` affiche, mais ne renvoie pas la valeur affichée.

---

## 11. Modules et imports

Tu dois savoir :

- importer un module entier ;
- importer un module avec un alias ;
- importer un nom précis depuis un module ;
- expliquer l'intérêt de découper un programme en modules ;
- connaître le rôle de la bibliothèque standard ;
- comprendre ce qui se passe à l'import d'un fichier.

Point de vigilance : un fichier importé exécute son code de premier niveau. Il
faut protéger le lancement du programme principal pour éviter des effets de bord.

---

## 12. Exceptions

Tu dois savoir :

- reconnaître les exceptions courantes : valeur invalide, type incorrect, clé
  absente, indice hors limites, division par zéro ;
- intercepter une exception ;
- lever une exception avec un message clair ;
- expliquer pourquoi il ne faut pas intercepter toutes les exceptions sans
  discernement ;
- distinguer une erreur de syntaxe d'une erreur à l'exécution.

---

## 13. Fichiers et JSON

Tu dois savoir :

- ouvrir un fichier en lecture et en écriture ;
- utiliser un contexte pour fermer automatiquement le fichier ;
- lire et écrire du texte ;
- convertir une structure Python en JSON et inversement ;
- gérer un fichier absent ;
- éviter d'écraser des données par erreur ;
- écrire de façon atomique (écrire puis remplacer) pour ne pas corrompre un
  fichier.

---

## 14. Classes et objets

Tu dois savoir :

- définir une classe et créer des objets ;
- écrire un constructeur et initialiser les attributs ;
- écrire des méthodes ;
- distinguer attribut d'instance et attribut de classe ;
- utiliser les méthodes magiques principales ;
- expliquer l'héritage et le polymorphisme ;
- respecter l'encapsulation.

Cette partie n'est pas nécessaire pour un programme procédural, mais elle fait
partie du cours et peut être demandée dans un projet.

---

## 15. Tests avec `unittest`

Tu dois savoir :

- nommer un fichier de test ;
- écrire une classe qui hérite de `unittest.TestCase` ;
- écrire des méthodes dont le nom commence par `test` ;
- utiliser les assertions principales ;
- tester un cas normal, un cas limite et un refus ;
- capturer une sortie pour garder un bilan propre ;
- lancer les tests en ligne de commande ;
- lire le résultat et reconnaître un succès ;
- expliquer pourquoi un test doit être indépendant des autres.

Assertions utiles : égalité, différence, vérité, fausseté, appartenance,
exception attendue.

> Règle : un test vérifie un seul comportement et s'exécute seul.

---

## 16. Documentation

Trois niveaux :

1. **Commentaire** : explique un choix, ignoré par Python.
2. **Docstring de module** : phrase en tête de fichier qui décrit le programme.
3. **Docstring de fonction** : décrit le rôle, les paramètres et le retour.

Tu dois savoir :

- écrire un bloc de conception avant le code ;
- documenter chaque fonction ;
- décrire les paramètres et la valeur de retour ;
- utiliser les annotations de type ;
- distinguer commentaire utile et commentaire inutile.

Un bon bloc de conception répond à : quelles données, quelles règles, quel
découpage, quel style de programmation.

---

## 17. Méthode de travail

1. Lire l'énoncé deux fois et surligner les exigences.
2. Décrire les données et les règles sur papier.
3. Découper le programme en fonctions à responsabilité unique.
4. Écrire les fonctions une par une, en commençant par les plus simples.
5. Tester à la main un scénario complet.
6. Écrire les tests automatiques et les lancer.
7. Relire les messages affichés et les cas limites.

Ordre conseillé : données, affichage, logique, boucle, tests.

---

## 18. Exercices d'entraînement (sans corrigé)

Aucun corrigé n'est fourni : c'est volontaire. Vérifie-toi avec les critères.

### Exercice 1 — Types

Décris le type de chaque information d'un petit catalogue de produits (numéro,
nom, prix, disponibilité). Justifie l'usage d'entiers pour les prix.

### Exercice 2 — Conditions

Écris une fonction qui indique si un montant est suffisant pour payer un prix.
Teste les cas égal, inférieur et supérieur.

Critère : les trois cas donnent le bon booléen.

### Exercice 3 — Boucles

Parcours une liste de prix et calcule le total, puis le prix moyen. Gère le cas
d'une liste vide.

Critère : le total et la moyenne sont corrects, et le cas vide ne plante pas.

### Exercice 4 — Dictionnaire

Crée un dictionnaire de notes par matière, puis affiche la moyenne, la meilleure
note et la matière correspondante.

Critère : le parcours utilise les clés et les valeurs correctement.

### Exercice 5 — Fonctions

Écris une fonction qui reçoit une liste de nombres et renvoie le plus grand,
sans utiliser la fonction intégrée prévue pour cela.

Critère : le résultat est correct pour une liste vide, un seul élément et
plusieurs éléments.

### Exercice 6 — Chaînes

Écris une fonction qui met en forme un montant en euros à partir de centimes,
avec deux chiffres après la virgule.

Critère : `50` donne `0,50 €`, `100` donne `1,00 €`, `1234` donne `12,34 €`.

### Exercice 7 — Tests

Écris trois tests `unittest` pour une fonction de ton choix : un cas normal, un
cas limite et un cas d'erreur.

Critère : la commande de test affiche un succès.

### Exercice 8 — Mini-projet

Écris un programme en ligne de commande qui gère un petit catalogue, encaisse un
montant, refuse un achat trop cher et rend la monnaie. Ajoute trois tests.

Critère : le programme tourne en boucle, s'arrête proprement et les tests
passent.

### Exercice 9 — Explication orale

Explique en trois minutes : la différence entre liste et tuple, entre `return`
et `print`, et l'intérêt des tests automatiques.

Critère : tu réponds sans notes et avec un exemple pour chaque point.

---

## 19. Auto-évaluation

1. Quelle est la différence entre `=` et `==` ?
2. Pourquoi éviter les flottants pour les montants ?
3. Quels sont les types modifiables et non modifiables ?
4. Comment parcourt-on les paires d'un dictionnaire ?
5. Que se passe-t-il si on lit une clé absente ?
6. Pourquoi `"1"` et `1` sont-ils différents comme clés ?
7. Quelle est la différence entre une liste et un tuple ?
8. Comment décompose-t-on un tuple ?
9. Quelle est la différence entre `return` et `print` ?
10. Que renvoie une fonction sans `return` ?
11. Qu'est-ce qu'une variable locale ?
12. Pourquoi protéger le lancement du programme principal ?
13. Quand utilise-t-on `break` ?
14. Que fait le cas par défaut d'un `match` ?
15. Quelle est la différence entre un commentaire et une docstring ?
16. À quoi sert une annotation de type ?
17. Quelles assertions connais-tu dans `unittest` ?
18. Pourquoi capturer la sortie dans un test ?
19. Comment lance-t-on les tests ?
20. Comment reconnaît-on un succès ?
21. Pourquoi un test doit-il être indépendant ?
22. Pourquoi les clés d'un dictionnaire doivent-elles être non modifiables ?
23. Comment copier une liste sans partager la même référence ?
24. Comment gérer un fichier absent ?
25. Pourquoi écrire un fichier de façon atomique ?

---

## 20. Checklist finale

- [ ] Je connais les types de base et leurs usages.
- [ ] Je sais écrire une condition à plusieurs branches.
- [ ] Je sais parcourir une liste et un dictionnaire.
- [ ] Je sais utiliser une boucle avec arrêt.
- [ ] Je sais décomposer un tuple.
- [ ] Je sais écrire une fonction avec paramètres et retour.
- [ ] Je distingue `return` et `print`.
- [ ] Je sais documenter un module et une fonction.
- [ ] Je sais importer un module et éviter les effets de bord.
- [ ] Je sais intercepter et lever une exception.
- [ ] Je sais lire et écrire un fichier JSON.
- [ ] Je sais écrire une classe simple.
- [ ] Je sais écrire et lancer des tests `unittest`.
- [ ] Je sais capturer une sortie dans un test.
- [ ] Je sais refaire un petit programme complet sans aide.

---

## 21. Ressources autorisées en contrôle

- W3Schools : <https://www.w3schools.com/python/>
- Documentation officielle Python : <https://docs.python.org/3/>

---

## 22. Chapitres du cours à relire

1. [`04-variables.md`](04-variables.md)
2. [`05-types-de-donnees.md`](05-types-de-donnees.md)
3. [`07-chaines.md`](07-chaines.md)
4. [`08-booleens-operateurs.md`](08-booleens-operateurs.md)
5. [`09-listes.md`](09-listes.md)
6. [`10-tuplets.md`](10-tuplets.md)
7. [`11-ensembles.md`](11-ensembles.md)
8. [`12-dictionnaires.md`](12-dictionnaires.md)
9. [`13-if-else.md`](13-if-else.md)
10. [`14-match.md`](14-match.md)
11. [`15-boucles.md`](15-boucles.md)
12. [`16-fonctions.md`](16-fonctions.md)
13. [`19-modules.md`](19-modules.md)
14. [`25-exceptions.md`](25-exceptions.md)
15. [`26-formatage-chaines.md`](26-formatage-chaines.md)
16. [`28-input.md`](28-input.md)
17. [`30-classes-objets.md`](30-classes-objets.md)
18. [`39-bases-donnees-json.md`](39-bases-donnees-json.md)
19. [`40b-tests-unittest.md`](40b-tests-unittest.md)
