# Cours Python complet

Cours de Python en français, structuré par chapitres. Il reprend le syllabus du
tutoriel Python de W3Schools (<https://www.w3schools.com/python/default.asp>) et
le réécrit de manière plus rigoureuse et plus profonde : modèle d'exécution,
mutabilité, gestion des erreurs, bonnes pratiques et cas limites sont ajoutés
chaque fois que c'est utile.

Le cours ne traite que les sujets demandés. Aucun framework, aucune bibliothèque
externe obligatoire, aucun emoji.

Ce cours fait partie d'un parcours en deux temps. Il se termine par un projet
complet, un distributeur de snacks et de café qui accepte les pièces de 0,10 €,
0,20 €, 0,50 €, 1 € et 2 €. Le projet est découpé en quatre itérations :
procédural ou orienté objet, avec ou sans persistance JSON. Un premier lab
procédural se fait juste avant les classes, puis le lab orienté objet clôt la
partie projet. Un chapitre sur les tests avec `unittest` et une fiche de
révision des fondamentaux complètent le cours. Le
[cours FastAPI](https://github.com/yugmerabtene/fastApi), qui vient ensuite,
approfondit le web et les bases de données avec son propre projet et MongoDB.

## Convention terminologique

Les termes techniques sont conservés en anglais, avec une phrase française
autour : `lazy evaluation`, `short-circuit evaluation`, `iterator`, `iterable`,
`generator`, `generator expression`, `decorator`, `context manager`,
`hashable`, `serialization`. Cette convention évite les calques comme
« évaluation paresseuse » et aligne le vocabulaire sur la documentation Python.

## Public visé

- Débutants qui veulent des bases solides et pas seulement des recettes.
- Personnes venant d'un autre langage qui veulent les idiomes Python corrects.
- Développeurs qui veulent réviser les fondamentaux sans relire la documentation.

## Prérequis

- Python 3.10 ou plus récent pour le cours principal.
- Les fonctionnalités plus récentes (3.11, 3.12) sont signalées quand elles
  changent quelque chose.
- Un terminal et un éditeur de texte.

## Installation rapide

```bash
python3 --version
python3 -m venv .venv
source .venv/bin/activate
python --version
```

Sous Windows, l'activation est `.venv\Scripts\activate`.

Aucune dependency n'est nécessaire pour suivre le cours. Les chapitres sur
`pip`, `json`, `re`, `datetime`, `math`, `venv` utilisent la bibliothèque
standard, sauf mention contraire.

## Comment suivre le cours

1. Lire les chapitres dans l'ordre.
2. Taper les exemples au lieu de les copier.
3. Comparer la sortie réelle avec la section « Sortie attendue ».
4. Faire les exercices proposés en fin de chapitre.
5. Ne passer au chapitre suivant qu'après avoir compris les pièges signalés.

## Plan du cours

### Démarrage

| # | Chapitre | Contenu |
|---|----------|---------|
| 00 | [Installer VSCode et exécuter du Python](00-guide-vscode.md) | Installation, environnement virtuel, exécution, débogage |

### Partie 1 — Fondamentaux

| # | Chapitre | Sujets W3Schools couverts |
|---|----------|---------------------------|
| 01 | [Introduction](01-introduction.md) | Python Intro |
| 02 | [Installation et prise en main](02-installation-get-started.md) | Get Started |
| 03 | [Syntaxe, sortie et commentaires](03-syntaxe-sortie-commentaires.md) | Syntax, Statements, Output, Comments |
| 04 | [Variables](04-variables.md) | Variables, Variable Names, Assign Multiple Values, Output Variables, Global Variables |
| 05 | [Types de données](05-types-de-donnees.md) | Data Types |
| 06 | [Nombres et conversion de type](06-nombres-casting.md) | Numbers, Casting |
| 07 | [Chaînes de caractères](07-chaines.md) | Strings (accès, slicing, méthodes, échappement, format) |
| 08 | [Booléens et opérateurs](08-booleens-operateurs.md) | Booleans, Operators (arithmétiques, affectation, comparaison, logiques, identité, appartenance, binaires, précédence) |

### Partie 2 — Collections

| # | Chapitre | Sujets W3Schools couverts |
|---|----------|---------------------------|
| 09 | [Listes](09-listes.md) | Lists (accès, modification, ajout, suppression, tri, copie, list comprehension) |
| 10 | [Tuples](10-tuplets.md) | Tuples (accès, mise à jour, déballage, méthodes) |
| 11 | [Ensembles](11-ensembles.md) | Sets, Frozenset (ajout, suppression, opérations d'ensembles) |
| 12 | [Dictionnaires](12-dictionnaires.md) | Dictionaries (accès, modification, imbrication, méthodes) |

### Partie 3 — Contrôle du flux

| # | Chapitre | Sujets W3Schools couverts |
|---|----------|---------------------------|
| 13 | [Conditions `if` / `else`](13-if-else.md) | If...Else, Elif, Shorthand, Nested If, Pass |
| 14 | [`match` / `case`](14-match.md) | Match |
| 15 | [Boucles `while`, `for` et `range`](15-boucles.md) | While Loops, For Loops, Range |
| 16 | [Fonctions](16-fonctions.md) | Functions, Arguments, `*args`/`**kwargs`, Scope, Decorators, Lambda, Recursion, Generators |

### Partie 4 — Structures et outils

| # | Chapitre | Sujets W3Schools couverts |
|---|----------|---------------------------|
| 17 | [Tableaux (`array`)](17-arrays.md) | Arrays |
| 18 | [Iterators et generators](18-iterateurs.md) | Iterators |
| 19 | [Modules et packages](19-modules.md) | Modules |
| 20 | [Dates et heures](20-dates.md) | Dates |
| 21 | [Module `math`](21-math.md) | Math |
| 22 | [JSON](22-json.md) | JSON |
| 23 | [Expressions régulières](23-regex.md) | RegEx |
| 24 | [`pip`](24-pip.md) | PIP |
| 25 | [Exceptions et `try` / `except`](25-exceptions.md) | Try...Except |
| 26 | [Formatage des chaînes](26-formatage-chaines.md) | String Formatting |
| 27 | [`None`](27-none.md) | None |
| 28 | [Entrée utilisateur](28-input.md) | User Input |
| 29 | [Environnements virtuels](29-venv.md) | VirtualEnv |
| 29b | [Lab — distributeur procédural](29b-lab-distributeur-procedural.md) | Mise en pratique avant les classes : fonctions, dictionnaires, JSON |

### Partie 5 — Programmation orientée objet

| # | Chapitre | Sujets W3Schools couverts |
|---|----------|---------------------------|
| 30 | [Classes et objets](30-classes-objets.md) | OOP, Classes/Objects, `__init__`, `self` |
| 31 | [Propriétés de classe](31-proprietes.md) | Class Properties |
| 32 | [Méthodes d'instance, de classe et statiques](32-methodes.md) | Class Methods |
| 33 | [Méthodes magiques](33-methodes-magiques.md) | Magic Methods (`__str__`, `__repr__`, `__eq__`, `__add__`, `__len__`, `__lt__`, `__contains__`, `__call__`) |
| 34 | [Héritage et polymorphisme](34-heritage-polymorphisme.md) | Inheritance, Polymorphism |
| 35 | [Encapsulation et classes internes](35-encapsulation-classes-internes.md) | Encapsulation, Inner Classes |

### Partie 6 — Fichiers

| # | Chapitre | Sujets W3Schools couverts |
|---|----------|---------------------------|
| 36 | [Lire des fichiers](36-lire-fichiers.md) | File Handling, Read Files |
| 37 | [Écrire et créer des fichiers](37-ecrire-fichiers.md) | Write/Create Files |
| 38 | [Supprimer des fichiers et dossiers](38-supprimer-fichiers.md) | Delete Files |

### Partie 7 — Projet

| # | Chapitre | Contenu |
|---|----------|---------|
| 39 | [Une base de données avec JSON](39-bases-donnees-json.md) | Schéma, chargement, validation, sauvegarde atomique |
| 40 | [Lab — distributeur orienté objet](40-projet-distributeur-POO.md) | Énoncé, correction, rendu de monnaie, tests, extensions |

Les corrections du projet se trouvent dans [`projets/`](projets/) avec un
[README](projets/README.md). Elles sont organisées en quatre itérations :

- `procedural/iteration-01` : procédural, données en mémoire ;
- `procedural/iteration-02` : procédural, persistance JSON ;
- `poo/iteration-01` : orienté objet, données en mémoire ;
- `poo/iteration-02` : orienté objet, persistance JSON.

### Partie 8 — Tests et révision

| # | Chapitre | Contenu |
|---|----------|---------|
| 40b | [Tester son code avec unittest](40b-tests-unittest.md) | unittest, assertions, cas limites, persistance JSON |
| 40c | [Fiche de révision des notions essentielles](40c-fiche-revision-python.md) | Types, collections, contrôle de flux, fonctions, documentation et tests |

## Conventions

- Les blocs `python` sont exécutables tels quels, sauf lorsqu'ils montrent
  volontairement une erreur ou le contenu d'un fichier à créer.
- Les extraits de projet sont signalés ; le code complet se trouve dans
  [`projets/`](projets/).
- La section « Sortie attendue » donne le résultat exact dans la console.
- Les commentaires `# ->` dans le code indiquent une valeur, pas une sortie.
- Les exercices sont indicatifs : la correction n'est pas fournie pour laisser
  place à la recherche personnelle.
- Les versions de Python sont précisées quand une syntaxe est récente.

## Environnement de référence

Le cours est vérifié avec Python 3.12.3. Les chapitres restent valables sur
Python 3.10 et 3.11, sauf indication contraire (par exemple `match`, introduit
en 3.10, ou les améliorations de messages d'erreur en 3.11).

## Avertissement sur les versions

Python 2 n'est plus maintenu depuis 2020. Ce cours est exclusivement Python 3.
Les exemples qui circulent encore sur Internet avec `print "texte"` ou
`raw_input()` sont obsolètes.
